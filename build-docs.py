#!/usr/bin/env python3
"""يولّد TOOLS.md من tools.json — مفيش جدول مكتوب بإيد."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent
d = json.load(open(ROOT/'tools.json', encoding='utf-8'))
ex = json.load(open(ROOT/'excluded.json', encoding='utf-8'))['items']
CATS = ['Agents','Android','Backend','DevOps']
TITLES = {'Agents':'Agents — أطر بناء المساعدين · الذاكرة · RAG · الأدوات · التقييم',
          'Android':'Android — كوتلن · Compose · بناء · اختبار',
          'Backend':'Backend — APIs · طوابير · تخزين',
          'DevOps':'DevOps — CI/CD · مراقبة · أسرار'}
AR = str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')
ar = lambda n: str(n).translate(AR)
def short(s, n=70):
    s = ' '.join((s or '').split())
    return (s[:n] + '…') if len(s) > n else s
def needs_cell(t):
    if not t['needs']:
        return 'مفيش إشارة في README' if t['readme_bytes'] else '[غير متحقق]'
    return ' · '.join(f"{n['label_ar']}: «{short(n['source_quote'],60)}»" for n in t['needs'])
def ready_cell(t):
    return ' · '.join(t['ready_ar']) if t['ready_ar'] else '[غير متحقق]'
def lic_cell(t):
    spdx = f"`{t['license_spdx']}`" if t['license_spdx'] else 'غير مصنّفة آليًا'
    return f"{spdx} · `{t['license_file']}`"
def cat_tables(cat):
    items = [t for t in d['tools'] if t['category']==cat]
    a = ['| الأداة | بتعمل إيه | بتفتح إيه | تتركب إزاي |','|---|---|---|---|']
    b = ['| الأداة | جاهزة إزاي (من ملفات البناء) | محتاجة إيه (بالاقتباس) | جارح: تستخدم؟ · فين | الرخصة · ملفها | آخر كوميت | ★ |','|---|---|---|---|---|---|---|']
    for t in items:
        n = t['repo'].split('/')[-1]
        a.append(f"| [{n}]({t['url']}) | {t['role_ar']} | {t['enables_ar']} | {t['compose_ar']} |")
        j = t['usable_for_jareh'] + (' · ' + ' / '.join(t['apply_to']) if t['apply_to'] else '')
        b.append(f"| {n} | {ready_cell(t)} | {needs_cell(t)} | {j} | {lic_cell(t)} | {(t['last_commit'] or '')[:10]} | {t['stars']} |")
    return len(items), '\n'.join(a), '\n'.join(b)
L = ['# التحليل — كل رقم مقيس، وكل ادعاء معاه اقتباسه','',
 f"**آخر دورة قياس: `{d['measured_at']}`.** المصدر: {d['measured_from']}.", '',
 f"**العدد: {ar(d['counts']['total'])} أداة** — " + ' · '.join(f"{c} {ar(d['counts'][c])}" for c in CATS) + '.', '',
 '**الشرط:** فيه ملف رخصة (مفتوح المصدر) · مش مؤرشف · آخر كوميت خلال ٣٦٥ يوم · نصّه مايقولش إنه محتاج دفع.', '',
 '**قاعدة الاقتباس:** أي حقل «محتاجة إيه» معاه `source_quote` بنصه من README المستودع. حقل بلا اقتباس = غير متحقق.', '',
 '**قاعدة الجاهزية:** «جاهزة إزاي» مقيسة من ملفات البناء في جذر المستودع (`pyproject.toml` · `package.json` · `Dockerfile` · `build.gradle`…) — **مش من الـREADME**.', '',
 '> الجدول ده مولَّد من `tools.json` بـ`python3 build-docs.py`. متعدّلوش بإيد.', '']
for cat in CATS:
    n, a, b = cat_tables(cat)
    L += [f'## {TITLES[cat]}', '', f'**{ar(n)} أداة.**', '', '**التحليل**', '', a, '', '**التحقق والجاهزية**', '', b, '']
yes_ = [t for t in d['tools'] if t['usable_for_jareh']=='yes']
dev_ = [t for t in d['tools'] if t['usable_for_jareh']=='needs_device']
no_  = [t for t in d['tools'] if t['usable_for_jareh']=='no']
def pick(keys):
    return [t for t in yes_ if set(t['apply_to']) & set(keys)]
L += ['## لجارح: نبدأ بإيه','',
      f"**{ar(len(yes_))} أداة `yes`** (تشتغل عندنا فعلًا) · **{ar(len(dev_))} `needs_device`** (محتاجة تليفون) · **{ar(len(no_))} `no`** (فيها مانع مقيس).", '',
      '**الترتيب بأمر المالك: الذاكرة والتقييم والأدوات الأول، وأندرويد بعدهم.**','']
for label, keys in [('memory — الذاكرة (بتتبني دلوقتي)',['memory']),
                    ('eval — التقييم (بوابته جديدة)',['eval']),
                    ('tools — الأدوات وMCP',['tools']),
                    ('backend',['backend']),
                    ('android-app',['android-app']),
                    ('publish',['publish'])]:
    items = pick([keys[0]])
    if not items: continue
    L += [f"### {label} — {ar(len(items))} أداة", '', '| الأداة | بتفتح إيه | تتركب إزاي | جاهزة إزاي |', '|---|---|---|---|']
    for t in items:
        L.append(f"| [{t['repo'].split('/')[-1]}]({t['url']}) | {t['enables_ar']} | {t['compose_ar']} | {ready_cell(t)} |")
    L.append('')
if dev_:
    L += ['### needs_device — محتاجة تليفون', '', '| الأداة | السبب |', '|---|---|']
    L += [f"| [{t['repo']}]({t['url']}) | {t['jareh_reason_ar']} |" for t in dev_]
    L.append('')
if no_:
    L += ['### no — مانع مقيس', '', '| الأداة | المانع |', '|---|---|']
    L += [f"| [{t['repo']}]({t['url']}) | {t['jareh_reason_ar']} |" for t in no_]
    L.append('')
L += ['## حقول غير متحققة (باسمها)','',
      'الحقول اللي مقدرتش أثبتها من المصدر. مكتوبة بدل ما نخمّنها:','',
      '| الأداة | الحقل | السبب |','|---|---|---|']
for t in d['tools']:
    if t['unverified']:
        why = {'license_spdx':'GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة)',
               'license_file':'مالقيتش ملف رخصة في الجذر',
               'ready':'مفيش ملف بناء في الجذر — البنية أعمق من مستوى واحد',
               'needs(readme)':'مفيش README خام في المستودع',
               'verified_at':'مفيش وقت قياس'}.get(t['unverified'][0],'—')
        L.append(f"| {t['repo']} | `{'`, `'.join(t['unverified'])}` | {why} |")
L += ['', '## مرفوض — بالسبب المقيس', '',
      f'عددها **{ar(len(ex))}**. كلها بسبب **حالة المستودع**، مش بسبب الرخصة.', '',
      '| المستودع | السبب | الرخصة | آخر كوميت |','|---|---|---|---|']
for e in ex:
    L.append(f"| [{e['repo']}]({e['url']}) | {e['exclusion_reason']} | {e.get('license_spdx') or '—'} | {(e.get('last_commit') or '—')[:10]} |")
L += ['', '## تحقّق بنفسك','', '```bash','./verify.sh                 # كل الأدوات','./verify.sh --only Android  # مجلد واحد','```','',
      'السكربت بيقيس تاني من GitHub API ويقارن بالبيانات، وبيخرج **بكود فشل** عند أي فرق.', '']
# حقن إحصاءات README بين العلامات
lines = ['| المجلد | عدد الأدوات المتحققة |','|---|---|']
for c in CATS: lines.append(f'| `{c}/` | {ar(d["counts"][c])} |')
lines.append(f'| **الإجمالي** | **{ar(d["counts"]["total"])}** |')
lines.append(''); lines.append(f'آخر قياس: `{d["measured_at"]}` — من GitHub API.')
rp = ROOT/'README.md'; rt = rp.read_text(encoding='utf-8')
a = '<!-- BEGIN GENERATED:stats -->'; b = '<!-- END GENERATED:stats -->'
if a in rt and b in rt:
    rt = rt.split(a)[0] + a + '\n' + '\n'.join(lines) + '\n' + b + rt.split(b)[1]
    rp.write_text(rt, encoding='utf-8')
    print('README stats injected')
(ROOT/'TOOLS.md').write_text('\n'.join(L), encoding='utf-8')
print('TOOLS.md written', (ROOT/'TOOLS.md').stat().st_size)
