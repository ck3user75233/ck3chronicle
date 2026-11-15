"""Create real, editable patch submissions from an existing single-run report.

Reads exported evidence only. Does not edit sources or assert any patch was made.
Usage: python prepare_patch_pilot.py REPORT_DIRECTORY [--count 5]
"""
import argparse
from collections import defaultdict
import hashlib
import html
import json
from pathlib import Path
import posixpath
import re
import zipfile


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def path_key(path):
    return posixpath.normpath(path.replace('\\', '/')).casefold()


def diagnostic_selector(record):
    # Only template + KEY bindings select the diagnostic. PARAM, REASON, VALUE,
    # line, full message and exact record digest are deliberately excluded.
    keys = [
        {'region': region['name'], 'component_index': region.get('component_index'),
         'slot_id': binding['slot_id'], 'type': binding['type'],
         'present': binding['present'], 'value': binding.get('value'),
         **({'raw_value': binding['raw_value']} if 'raw_value' in binding else {})}
        for region in record['values']['regions'] for binding in region['bindings']
        if binding['type'] in {'KEY', 'OPTIONAL_KEY'}
    ]
    keys.sort(key=lambda key: (key['region'], str(key['component_index']), key['slot_id']))
    return {'model_revision': record['definition']['model_revision'],
            'template_id': record['definition']['template_id'], 'keys': keys}


def signature(selector):
    return json.dumps(selector, sort_keys=True, ensure_ascii=True, separators=(',', ':'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report', type=Path)
    parser.add_argument('--count', type=int, default=5)
    args = parser.parse_args()
    if not 1 <= args.count <= 20:
        parser.error('--count must be between 1 and 20')
    out = args.report.resolve()
    analysis = load(out / 'file-analysis.json')
    if analysis['run_labels'] != ['R1']:
        parser.error('Expected one run')
    snapshot = load(out / 'R1/snapshot.json')
    sources = load(out / 'R1/sources.json')
    cases = load(out / 'R1/all-cases.json')
    agent = load(out / 'agent-report.json')
    records = {f'C{record["ordinal"]}': record for record in snapshot['records']}
    run = snapshot['run']
    by_diagnostic = defaultdict(list)
    selectors = {}
    for cid, record in records.items():
        selector = diagnostic_selector(record)
        key = signature(selector)
        selectors[key] = selector
        by_diagnostic[key].append(cid)

    submissions = []
    for file in analysis['files']:
        target_keys = {signature(diagnostic_selector(records[cid.split(':', 1)[1]]))
                       for cid in file['seed_cases'] if cid.split(':', 1)[1] in records}
        provider = sources['providers'][file['path']]
        if not target_keys or not provider['winner']:
            continue
        winner = sources['files'][provider['winner']]
        targets = []
        for key in target_keys:
            matching = [cid for cid in by_diagnostic[key]
                        if path_key(file['path']) in {path_key(ref['path']) for ref in cases[cid]['references']}]
            assert matching
            lines = defaultdict(int)
            for cid in matching:
                for line in {ref['line'] for ref in cases[cid]['references']
                             if path_key(ref['path']) == path_key(file['path'])}:
                    lines[line] += records[cid]['occurrence_count']
            representative = max(matching, key=lambda cid: (records[cid]['occurrence_count'], cid))
            total = sum(records[cid]['occurrence_count'] for cid in matching)
            targets.append({
                **selectors[key],
                'reference': {'run_id': run['run_id'], 'report_file_section': file['id'],
                              'example_case': 'R1:' + representative,
                              'template_display': agent['templates'][selectors[key]['template_id']],
                              'example_message': cases[representative]['message'],
                              'occurrences_in_source_file': total,
                              'locations': [{'line': line, 'occurrences': count}
                                            for line, count in sorted(lines.items(), key=lambda pair: pair[0] or 0)]},
            })
        targets.sort(key=lambda target: (-target['reference']['occurrences_in_source_file'], signature(target)))
        for index, target in enumerate(targets, 1):
            target['target_id'] = f'T{index:02}'
        submissions.append({
            'submission_id': f'P{len(submissions)+1:02}', 'status': 'draft',
            'agent': '', 'completed_at': '', 'explanation': '',
            'source_files': [{
                'relative_path': file['path'], 'physical_path': winner['physical_path'],
                'mod_name': winner['mod'], 'mod_root': winner['mod_root'],
                'mod_stable_id': winner['stable_id'],
                'reference_validation': {'checked_at': sources['checked_at'],
                                         'load_order': winner['load_order'], 'sha256': winner['sha256']},
            }],
            'patch_files': [], 'targets': targets, 'include_other_source_mod_diagnostics': True,
        })
        if len(submissions) == args.count:
            break
    if not submissions:
        raise ValueError('No classified diagnostic with a resolved file provider is available for a real draft')
    document = {'schema': 'ck3chronicle.patch-submissions.v1',
                'reference_run': run['run_id'],
                'matching': 'template_and_all_key_bindings_within_source_or_patch_paths',
                'submissions': submissions}
    template = out / 'patch-submissions.template.json'
    template.write_text(json.dumps(document, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')
    instructions = f'''PATCH PILOT — {run['run_id']}

Read report.html first. The main top-20 diagnostics, syntax top five and file
consolidation are followed by the patch-submission appendix. The report embeds
the same JSON template and offers a download button, so the HTML can travel alone.

PATCHING AGENT HANDOFF

1. Save patch-submissions.template.json as patch-submissions.json. It contains
   {len(submissions)} DRAFT submissions based on genuine stored records. These are proposed
   work items, not claims that patches have been made. Keep only the submissions
   you actually complete. Remove untargeted entries from a submission's targets.
2. Preserve the model_revision, template_id and complete keys array for each
   selected target. These were copied from stored typed bindings. The reference
   message, line numbers and counts are context, not matching conditions.
   KEY and OPTIONAL_KEY (including absent optional keys) are matched exactly.
   PARAM, REASON, VALUE, character IDs, line numbers and complete message text
   are not additional conditions. An empty keys array means that template has
   no KEY bindings; it is not a wildcard for other templates.
3. Confirm source_files are the files you addressed. They name the currently
   resolved winning providers in this report. Do not substitute a basename for
   the full game-relative path or full physical path.
4. Fill patch_files with one object per file you created or edited:
   {{"relative_path":"common/.../actual-file.txt",
     "physical_path":"C:/absolute/path/to/actual-file.txt"}}
   Use the actual paths, not these placeholders. For an edit in place, enter
   the same actual physical path in patch_files. For a full-file override,
   retain its matching game-relative path and supply the patch's physical path.
5. Fill agent, completed_at (ISO-8601 with timezone) and explanation. Explain
   what you actually changed and which listed target(s) it addresses. Do not
   fill these fields with planned work. Set status to submitted only after the
   files are written. Do not invent fixes or claim success from this baseline.
6. Return patch-submissions.json to the owner, together with the completed patch
   work. There is no need to return the report's raw export/evidence directories.

WHAT THE FOLLOW-UP REPORT WILL COUNT

For each submission, the target is template + all KEY bindings, restricted to
the union of its source/patch game-relative paths. Each matching occurrence is
counted once, including when a stack names more than one of those paths.
The targeted count includes all records in the new run, not just its top 20.
The baseline target counts here include multi-file stacks mentioning the source
file. The earlier consolidation's file total counts single-file occurrences only.
Other diagnostics in those files are listed separately. Source-mod-wide results
are a separate collapsible section controlled by include_other_source_mod_diagnostics.
Load-order resolution identifies the winning physical file for a full override.
The submitted explanation is retained alongside the deterministic results.

This package prepares real submissions. It does not claim any patch has been
applied and contains no post-patch results. The --patches evaluation option is
not yet implemented; return the completed JSON for the next pilot step.

FILES TO SHARE

report.html — human report, file details and embedded submission template.
patch-submissions.template.json — editable draft submissions.
agent-report.json — compact exact diagnostic/source evidence for the agent.
README.txt — these instructions.
'''
    (out / 'README.txt').write_text(instructions, encoding='utf-8')
    esc = lambda value: html.escape(str(value))
    parts = ['<!-- patch-pilot:start --><section id="patch-submissions"><h2>Patch submissions for the next run</h2>',
             '<p>These '+str(len(submissions))+' draft submissions identify real diagnostics and resolved source files. '
             'The patching agent supplies the files it changes and its explanation, then returns the completed JSON.</p>',
             '<p><button type="button" onclick="downloadPatchSubmissions()">Download editable submissions JSON</button> '
             '<a href="patch-submissions.template.json" download>Companion JSON file</a> · '
             '<a href="README.txt">Agent instructions</a></p>',
             '<p><b>Match: template + all KEY bindings + source/patch paths.</b> '
             'Line numbers and example messages are follow-up information, not match conditions. '
             'The table below contains baseline counts from this run, not post-patch results. '
             'Target counts include stacks mentioning the source file; the earlier consolidation file totals count single-file occurrences only.</p>',
             '<div class="scroll"><table><colgroup><col style="width:9%"><col style="width:44%"><col style="width:34%"><col style="width:13%"></colgroup><thead><tr><th>Draft</th><th>Source file / winning provider</th>'
             '<th>Targeted diagnostic</th><th>Baseline occurrences</th></tr></thead><tbody>']
    for submission in submissions:
        source = submission['source_files'][0]
        for target in submission['targets']:
            key_text = ', '.join(key['slot_id'] + '=' + str(key['value']) if key['present'] else key['slot_id'] + '=(absent)'
                                 for key in target['keys']) or '(no KEY bindings)'
            parts.append('<tr><td><a href="#patch-'+submission['submission_id']+'">'+submission['submission_id']+'</a> · '+target['target_id']+'</td><td><b>'+esc(source['mod_name'])+'</b><code>'+esc(source['relative_path'])+'</code><code>'+esc(source['physical_path'])+'</code></td><td><code>'+esc(target['template_id'])+'</code>'+esc(key_text)+'</td><td>'+format(target['reference']['occurrences_in_source_file'], ',')+'</td></tr>')
    parts.append('</tbody></table></div>')
    for submission in submissions:
        parts.append('<details id="patch-'+submission['submission_id']+'"><summary>'+submission['submission_id']+' · '+esc(submission['source_files'][0]['relative_path'])+'</summary><div class="body">')
        parts.append('<p><b>Patch files, agent, completion time and explanation:</b> agent to complete in JSON. Status: draft.</p>')
        for target in submission['targets']:
            reference = target['reference']
            parts.append('<h3>'+target['target_id']+' · '+format(reference['occurrences_in_source_file'], ',')+' baseline occurrences</h3><p><a href="#'+reference['report_file_section']+'">Open the complete source-file diagnostic inventory</a></p><b>Diagnostic template</b><pre>'+esc(reference['template_display'])+'</pre><b>Exact KEY bindings</b><pre>'+esc(json.dumps(target['keys'],ensure_ascii=False,indent=2))+'</pre><b>Example diagnostic</b><pre>'+esc(reference['example_message'])+'</pre><p>Recorded source lines: '+esc('; '.join(str(item['line'])+' ('+str(item['occurrences'])+')' for item in reference['locations']))+'</p>')
        parts.append('</div></details>')
    parts.append('<details><summary>Instructions for the patching agent</summary><div class="body"><pre>'+esc(instructions)+'</pre></div></details>')
    payload = json.dumps(document, ensure_ascii=True).replace('<', '\\u003c').replace('&', '\\u0026')
    parts.append('<script type="application/json" id="patch-submissions-data">'+payload+'</script><script>function downloadPatchSubmissions(){const data=JSON.parse(document.getElementById("patch-submissions-data").textContent);const url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)+"\\n"],{type:"application/json"}));const a=document.createElement("a");a.href=url;a.download="patch-submissions.json";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)}</script></section><!-- patch-pilot:end -->')
    report = out / 'report.html'
    body = report.read_text(encoding='utf-8')
    body = re.sub(r'<!-- patch-pilot:start -->.*?<!-- patch-pilot:end -->', '', body, flags=re.S)
    body = body.replace('</main>', ''.join(parts) + '</main>')
    if 'href="#patch-submissions"' not in body:
        body = body.replace('</nav>', '<a href="#patch-submissions">Patch submissions</a></nav>', 1)
    # Empty commentary placeholders are not useful to the patching agent.
    body = re.sub(r'<div class="panel"><b>Caveats</b><p[^>]*>.*?</p></div>', '', body, flags=re.S)
    report.write_text(body, encoding='utf-8')
    result = {'status': 'passed', 'reference_run': run['run_id'], 'draft_submissions': len(submissions),
              'target_count': sum(len(item['targets']) for item in submissions),
              'template_keys_extracted_from_stored_bindings': True,
              'baseline_counts_recomputed_from_all_classified_records': True,
              'template_sha256': hashlib.sha256(template.read_bytes()).hexdigest(),
              'applied_patches': 0}
    (out / 'patch-template-verification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    bundle = out / ('patch-pilot-' + run['run_id'] + '.zip')
    with zipfile.ZipFile(bundle, 'w', zipfile.ZIP_DEFLATED) as archive:
        for name in ['report.html', 'agent-report.json', 'patch-submissions.template.json', 'README.txt']:
            archive.write(out / name, name)
    print(json.dumps({**result, 'report':str(report),'submissions':str(template),'zip':str(bundle)},indent=2))


if __name__ == '__main__':
    main()
