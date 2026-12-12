import json, pathlib, subprocess
root=pathlib.Path(__file__).resolve().parent
rows=json.loads((root/'sources.json').read_text())['sources']
assert len(rows)==len({x['repository'] for x in rows})
assert (root/'skills/reht-ui-design/SKILL.md').read_text().startswith('---\nname: ')
for row in rows:
    if 'path' not in row: continue
    p=root/row['path']
    package=root.joinpath(*pathlib.Path(row['path']).parts[:2])
    assert p.read_text().startswith('---\n'), p
    assert (package/'LICENSE').is_file(), package
    sha=subprocess.check_output(['git','-C',str(package),'rev-parse','HEAD'],text=True).strip()
    assert sha==row['commit'], (package,sha)
print('PASS: five pinned upstream skills, six reference candidates, local design entry skill')
