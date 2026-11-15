"""Evaluate linguistic KEY nominations against retained, annotated native spans.

Research only: reads a pinned package for token boundaries, never trains, edits
definitions, publishes a package, or writes runtime state. Inputs and results
belong outside Git. Existing opaque spans and KEY assignments remain protected.
"""
from pathlib import Path
import argparse
import collections
import hashlib
import html
import json
import re
import sys
import time
from functools import lru_cache


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--dataset', required=True, type=Path)
    cli.add_argument('--protocol', required=True, type=Path)
    cli.add_argument('--package-identity', required=True, type=Path)
    cli.add_argument('--nltk-data', required=True, type=Path)
    cli.add_argument('--dependencies', required=True, type=Path)
    cli.add_argument('--output', required=True, type=Path)
    cli.add_argument('--require-ner', action='store_true', help='Fail without writing results unless the NER dependency and model load.')
    args = cli.parse_args()
    repo = Path(__file__).resolve().parents[2]
    sys.path[:0] = [str(args.dependencies), str(repo / 'src'), str(repo / 'tools')]
    import nltk
    from nltk.corpus import wordnet as wn
    from ck3chronicle.pipeline.model import load_package
    from template_learning.matching_primitives import key_piece_sequence

    nltk.data.path.insert(0, str(args.nltk_data))
    wn.ensure_loaded()
    protocol = json.loads(args.protocol.read_bytes())
    rows = json.loads(args.dataset.read_bytes())
    identity = json.loads(args.package_identity.read_bytes())
    package = load_package(identity['path'], expected_manifest_sha256=identity['manifest_sha256'])
    parser = package.parser
    rules = package.data.get('owner_rules')
    if rules is None:
        rules = json.loads((Path(identity['path']) / 'owner_rules.json').read_bytes())
    joiners = rules['inference_policy']['key_syntax']['joiners']
    try:
        import numpy
        if not getattr(numpy, '__version__', None) or not callable(getattr(numpy, 'array', None)):
            raise ImportError('NumPy import is incomplete or its files are inaccessible to this process.')
        chunker = nltk.chunk.ne_chunker()
        ner_status = dict(available=True, numpy_version=numpy.__version__)
    except (ImportError, LookupError) as exc:
        chunker = None
        ner_status = dict(available=False, reason=str(exc))
    if args.require_ner and chunker is None:
        raise SystemExit('NER preflight failed: ' + ner_status['reason'] + '. No new results written.')
    arms = protocol['arms']
    entity_classes = set(protocol['wordnet_entity_classes'])
    cues = '|'.join(re.escape(x) for x in protocol['context_cues'])
    cue = re.compile(r'\b(?:' + cues + r')\s*:?\s*[\x27\x22`]?\s*$', re.I)
    culture_cue = re.compile(r'\bCulture missing localization for\s+$')
    score = {a: collections.Counter() for a in arms}
    per_family = collections.defaultdict(lambda: {a: collections.Counter() for a in arms})
    proposals = []
    linguistic_rows = []
    started = time.perf_counter()

    @lru_cache(maxsize=None)
    def senses(text):
        return [dict(id=s.name(), pos=s.pos(), category=s.lexname(), definition=s.definition())
                for s in wn.synsets(text)]

    for ordinal, row in enumerate(rows, 1):
        raw = row['native'].encode('utf-8', 'surrogateescape')
        source = parser.Source('retained NLP evaluation', raw)
        pieces = [(p.kind, p.text) for p in parser.lexical_pieces(source, parser.Span(0, len(raw)))]
        assert ''.join(t for _, t in pieces) == row['native']
        tokens, spans, position = [], [], 0
        for kind, text in pieces:
            end = position + len(text.encode('utf-8', 'surrogateescape'))
            if kind == 'token':
                tokens.append(text)
                spans.append((position, end))
            position = end
        tags = nltk.pos_tag(tokens, lang='eng')
        entities = []
        if chunker is not None:
            offset = 0
            for node in chunker.parse(tags):
                if isinstance(node, nltk.Tree):
                    count = len(node.leaves())
                    entities.append(dict(label=node.label(), span=[spans[offset][0], spans[offset + count - 1][1]],
                                         text=raw[spans[offset][0]:spans[offset + count - 1][1]].decode('utf-8', 'surrogateescape')))
                    offset += count
                else:
                    offset += 1
        for cap in row['captures']:
            if cap.get('span'):
                a, b = cap['span']
                assert raw[a:b].decode('utf-8', 'surrogateescape') == cap['value'], (row['id'], cap)
        row_out = dict(id=row['id'], family=row['family'], review_id=row.get('review_id'),
                       native=row['native'], entities=entities, targets=[])
        for target in row['targets']:
            a, b = target['span']
            assert raw[a:b].decode('utf-8', 'surrogateescape') == target['text']
            tagged = [(text, tag) for (text, tag), (x, y) in zip(tags, spans) if x < b and y > a]
            lexical = senses(target['text'])
            entity_senses = [s for s in lexical if s['category'] in entity_classes]
            matching_entities = [e for e in entities if e['span'][0] <= a and e['span'][1] >= b]
            prefix = raw[:a].decode('utf-8', 'surrogateescape')
            has_cue = bool(cue.search(prefix) or culture_cue.search(prefix))
            fragment = parser.Source('genuine target span', raw[a:b])
            target_pieces = [(p.kind, p.text) for p in parser.lexical_pieces(fragment, parser.Span(0, b-a))]
            key_shape = key_piece_sequence(target_pieces, joiners)
            pos = bool(tagged) and all(tag in ('NNP', 'NNPS') for _, tag in tagged)
            nominal = bool(tagged) and all(tag.startswith('NN') or tag.startswith('JJ') for _, tag in tagged)
            nominal_or_symbol = nominal or '_' in target['text']
            cue_match = cue.search(prefix)
            quote_boundary_ok = True
            if cue_match and prefix.rstrip().endswith(("'", '"', '`')):
                quote_boundary_ok = raw[b:].startswith(prefix.rstrip()[-1].encode())
            refined_context = has_cue and nominal_or_symbol and quote_boundary_ok
            wn_vote = bool(entity_senses)
            ner_vote = bool(matching_entities)
            votes = dict(baseline=False, pos_proper=pos, wordnet_entity=wn_vote,
                         ner_entity=ner_vote if chunker is not None else None,
                         pos_or_wordnet=pos or wn_vote, context_only=has_cue,
                         context_and_wordnet=has_cue and wn_vote,
                         context_and_any_nlp=has_cue and (wn_vote or pos or ner_vote),
                         context_pos_boundary=refined_context,
                         context_pos_boundary_wordnet=refined_context and wn_vote)
            # This is a nomination simulation only. It cannot alter native spans.
            existing_key = target['baseline'] in ('KEY', 'OPTIONAL_KEY')
            eligible = key_shape and target['role'] not in ('protected', 'held', 'unresolved') and (
                target['baseline'] == 'literal' or target['approved_override'])
            predictions = {}
            for arm in arms:
                if votes[arm] is None:
                    continue
                nominate = bool(votes[arm] and eligible and not existing_key)
                prediction = existing_key or nominate
                predictions[arm] = dict(raw_vote=bool(votes[arm]), nominate=nominate, key=prediction)
                outcome = None
                if target['role'] == 'KEY':
                    outcome = 'key_correct' if prediction else 'key_missed'
                elif target['role'] == 'literal':
                    outcome = 'literal_wrongly_key' if prediction else 'literal_preserved'
                elif target['role'] == 'existing_KEY':
                    outcome = 'existing_key_preserved' if prediction else 'existing_key_lost'
                elif target['role'] in ('protected', 'held', 'unresolved'):
                    outcome = 'excluded_with_raw_vote' if votes[arm] else 'excluded_without_raw_vote'
                if outcome:
                    score[arm][outcome] += 1
                    per_family[row['family']][arm][outcome] += 1
                if nominate:
                    score[arm]['new_nominations'] += 1
                    if target['role'] == 'KEY' and not existing_key:
                        score[arm]['new_correct_key'] += 1
                    elif target['role'] == 'literal':
                        score[arm]['new_wrong_key'] += 1
                    proposals.append(dict(arm=arm, row_id=row['id'], target_id=target['id'],
                        family=row['family'], native=row['native'], target=target,
                        scope_occurrences=row['scope_occurrences'], provenance=row['provenance']))
            row_out['targets'].append(dict(**target, pos=tagged, senses=lexical,
                entity_senses=entity_senses, matching_entities=matching_entities,
                context_cue=has_cue, key_shape=key_shape, eligible=eligible, predictions=predictions))
        linguistic_rows.append(row_out)
        if ordinal % 100 == 0:
            print('Processed', ordinal, '/', len(rows), flush=True)
    result = dict(messages=len(rows), targets=sum(len(r['targets']) for r in rows),
        nltk_version=nltk.__version__, wordnet_version=wn.get_version(), ner=ner_status,
        arms={a: dict(score[a]) if a != 'ner_entity' or chunker is not None else dict(unavailable=True)
              for a in arms}, families={f: {a: dict(v) for a, v in stats.items()} for f, stats in per_family.items()},
        elapsed_seconds=time.perf_counter()-started,
        dataset_sha256=hashlib.sha256(args.dataset.read_bytes()).hexdigest(),
        protocol_sha256=hashlib.sha256(args.protocol.read_bytes()).hexdigest(),
        tool_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        current_candidate=identity['package_id'], runtime_model_unchanged=True,
        notes=['Nomination simulation, not reclassification or training.',
               'Existing KEY and opaque spans are protected; no grouping/status/coverage change measured.',
               'Reviewer controls and training/review overlap preclude independent accuracy claims.',
               'context_and_any_nlp uses only the components reported available.'])
    args.output.mkdir(parents=True, exist_ok=True)
    for filename, value in [('results.json', result), ('linguistic-evidence.json', linguistic_rows), ('proposals.json', proposals)]:
        (args.output / filename).write_text(json.dumps(value, ensure_ascii=True, indent=2), encoding='utf-8')
    page = ['<!doctype html><meta charset="utf-8"><title>NLP clue comparison</title><style>html{color-scheme:light;color:#18222d;background:#fff}body{font:16px system-ui;margin:30px;max-width:1250px;color:#18222d;background:#fff}pre{white-space:pre-wrap;overflow-wrap:anywhere;padding:12px;background:#f1f4f7;color:#18222d}td,th{border:1px solid #aaa;padding:8px}table{border-collapse:collapse}a{color:#174d99}</style><h1>Bounded NLP clue comparison</h1><p>No learner build. Counts are annotated native target positions; they are not independent accuracy or runtime coverage.</p><pre>' + html.escape(json.dumps(result, indent=2)) + '</pre>']
    for row in linguistic_rows:
        changed = [t for t in row['targets'] if any(p['nominate'] for p in t['predictions'].values())]
        if not changed:
            continue
        page.append('<details id="' + row['id'] + '"><summary>' + html.escape(row['id'] + ' / ' + (row['review_id'] or row['family'])) + '</summary><pre>' + html.escape(row['native']).replace('\x15', '\\u0015') + '</pre>')
        for t in changed:
            page.append('<pre>' + html.escape(json.dumps(t, ensure_ascii=False, indent=2)) + '</pre>')
        page.append('</details>')
    (args.output / 'review.html').write_text(''.join(page), encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k != 'families'}, indent=2))


if __name__ == '__main__':
    main()
