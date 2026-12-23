import json, sys
with open('data/indian-exam-specs-2027.json', encoding='utf-8') as f:
    rows = json.load(f)
assert len(rows) >= 10, 'Expected >=10 exam presets'
for r in rows:
    assert 1 <= r['min_kb'] < r['max_kb'] <= 1000, f"Invalid KB range in {r['id']}"
    assert r['dpi'] in (200, 300, 600), f"Unexpected DPI in {r['id']}"
    assert r['tool_url'].startswith('https://fixkb.in/'), f"Invalid URL in {r['id']}"
print(f'Validated {len(rows)} exam specification entries cleanly.')
