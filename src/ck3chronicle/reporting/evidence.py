"""Lossless reporting exports from public stored records and native review shards."""
import hashlib
import json
from pathlib import Path


def definition_key(definition):
    return ':'.join(definition[k] for k in ('contract_version', 'model_revision', 'template_id'))


def stored_export(records):
    definitions, rows = {}, []
    for record in records:
        key = definition_key(record['definition'])
        if key in definitions and definitions[key] != record['definition']:
            raise ValueError('Conflicting stored definition: ' + key)
        definitions[key] = record['definition']
        rows.append({**{k: v for k, v in record.items() if k != 'definition'}, 'definition_ref': key})
    return {'definitions': definitions, 'records': rows}


def typed_fields(record):
    provenance = {r['name']: r for r in record['provenance']['regions']}
    return [{'region': region['name'], **binding,
             'source_span': provenance[region['name']]['binding_spans'][index]}
            for region in record['values']['regions']
            for index, binding in enumerate(region['bindings'])]


def review_bodies(snapshot, directory):
    directory = Path(directory)
    log = directory / 'review-log.bin'
    manifest = directory / 'review-manifest.json'
    raw = (log if log.exists() else Path(snapshot['review_paths']['log_reference'])).read_bytes()
    meta = json.loads((manifest if manifest.exists() else Path(snapshot['review_paths']['manifest_reference'])).read_bytes())
    if hashlib.sha256(raw).hexdigest() != snapshot['review']['log_sha256'] or meta['log_sha256'] != snapshot['review']['log_sha256']:
        raise ValueError('Review shard hash mismatch')
    if meta['input_log_sha256'] != snapshot['run']['log_sha256']:
        raise ValueError('Review shard belongs to a different input')
    bodies = {}
    for emission in meta['emissions']:
        start, end = emission['shard_span']
        header_size = emission['header_span'][1] - emission['header_span'][0]
        body = raw[start + header_size:end]
        digest = hashlib.sha256(body).hexdigest()
        item = bodies.setdefault(digest, {'message': body.decode('utf-8', errors='surrogateescape'),
            'message_sha256': digest, 'count': 0, 'emissions': []})
        item['count'] += 1
        item['emissions'].append({**emission,
            'header': raw[start:start + header_size].decode('utf-8', errors='surrogateescape'),
            'emission_sha256': hashlib.sha256(raw[start:end]).hexdigest()})
    if sum(b['count'] for b in bodies.values()) != snapshot['run']['counters']['review_emissions']:
        raise ValueError('Review emission count mismatch')
    return list(bodies.values())
