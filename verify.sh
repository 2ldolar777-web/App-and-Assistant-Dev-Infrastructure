#!/usr/bin/env bash
# verify.sh — يقيس كل أداة في tools.json تاني من GitHub API ويقارنها باللي مكتوب.
#
#   ./verify.sh                 # كل الأدوات
#   ./verify.sh --only Android  # مجلد واحد
#   ./verify.sh --limit 5       # أول ٥ (تجربة سريعة)
#   ./verify.sh --json          # مخرجات للبرامج
#
# محتاج curl + python3. التوكن اختياري بس بيرفع الحد:  GITHUB_TOKEN=xxx ./verify.sh
# كود الخروج: 0 مطابق · 1 فيه اختلاف · 2 فيه حقول مااتقاستش
set -uo pipefail
cd "$(dirname "$0")"
exec python3 - "$@" <<'PY'
import json, os, sys, urllib.request, urllib.error, datetime
args = sys.argv[1:]; only=None; limit=None; as_json=False; i=0
while i < len(args):
    a=args[i]
    if a=='--only' and i+1<len(args): only=args[i+1]; i+=2
    elif a=='--limit' and i+1<len(args): limit=int(args[i+1]); i+=2
    elif a=='--json': as_json=True; i+=1
    else: print(f'خيار مش معروف: {a}', file=sys.stderr); sys.exit(64)
TOKEN = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
HDR = {'Accept':'application/vnd.github+json','User-Agent':'cci-verify','X-GitHub-Api-Version':'2022-11-28'}
if TOKEN: HDR['Authorization'] = f'Bearer {TOKEN}'
def get(u):
    r = urllib.request.Request(u, headers=HDR)
    try:
        with urllib.request.urlopen(r, timeout=25) as x: return x.status, json.loads(x.read().decode())
    except urllib.error.HTTPError as e: return e.code, None
    except Exception: return -1, None
d = json.load(open('tools.json', encoding='utf-8'))
tools = d['tools']
if only: tools=[t for t in tools if t['category'].lower()==only.lower()]
if limit: tools=tools[:limit]
rows=[]; bad=0; unk=0
for t in tools:
    repo=t['repo']
    st,r = get(f'https://api.github.com/repos/{repo}')
    if st!=200 or not r:
        unk+=1; rows.append({'repo':repo,'state':'UNKNOWN','detail':f'repo http {st}'+(' (حد المعدل؟)' if st in (403,429) else '')}); continue
    diffs=[]
    if r['archived']!=t['archived']: diffs.append(f"archived: البيانات={t['archived']} · GitHub={r['archived']}")
    st2,l = get(f'https://api.github.com/repos/{repo}/license')
    nf = l.get('path') if (st2==200 and l) else None
    if t.get('license_file') and t.get('license_file_source')=='api' and nf!=t['license_file']:
        diffs.append(f"license_file: البيانات={t['license_file']} · GitHub={nf}")
    st3,cm = get(f'https://api.github.com/repos/{repo}/commits?per_page=1')
    nl = None
    if st3==200 and cm:
        c=cm[0]['commit']; nl=(c.get('committer') or c.get('author') or {}).get('date')
    if nl!=t['last_commit']: diffs.append(f"last_commit: البيانات={t['last_commit']} · GitHub={nl}")
    if diffs: bad+=1; rows.append({'repo':repo,'state':'MISMATCH','detail':' | '.join(diffs)})
    else: rows.append({'repo':repo,'state':'OK','detail':''})
s = {'checked':len(rows),'ok':len(rows)-bad-unk,'mismatch':bad,'unknown':unk,
     'data_measured_at':d['measured_at'],
     'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z'),
     'authenticated':bool(TOKEN)}
if as_json: print(json.dumps({'summary':s,'rows':rows}, ensure_ascii=False, indent=1))
else:
    for r in rows:
        print(('  OK        '+r['repo']) if r['state']=='OK' else f"  {r['state']:9} {r['repo']}" + (f"\n            {r['detail']}" if r['detail'] else ''))
    print(); print(f"اتفحص {s['checked']} · مطابق {s['ok']} · مختلف {s['mismatch']} · مااتقاسش {s['unknown']}")
    print(f"البيانات متقاسة في {s['data_measured_at']} · التحقق اتعمل في {s['checked_at']}")
    if not TOKEN: print('من غير توكن الحد ٦٠ طلب/ساعة — لو UNKNOWN كتير: GITHUB_TOKEN=... ./verify.sh')
sys.exit(1 if bad else (2 if unk else 0))
PY
