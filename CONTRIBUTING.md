# قواعد الإضافة

## شروط الدخول (كلها مقيسة من GitHub API)
1. **فيه ملف رخصة** في جذر المستودع (مفتوح المصدر). الرخصة بتتسجل زي ما هي — **مش بتفلتر**.
2. **مش مؤرشف** (`archived=false`).
3. **آخر كوميت على الفرع الافتراضي خلال ٣٦٥ يوم.**
4. **نصّ المستودع مايقولش إنه محتاج دفع** (يبقى في قايمة «مرفوض وليه»).

## ممنوع رقم مقدّر
كل رقم في `tools.json` مقيس، ومعه `verified_at` (بالثانية) و`source` (الروابط اللي جابت الرقم). أي حقل مااتقاسش بيتكتب اسمه في `unverified` — **مفيش تخمين**.

## قاعدة الاقتباس
أي حقل في `needs` (مفتاح API · GPU · حساب · دفع) لازم معاه **`source_quote`** بنصه من README المستودع. **حقل بلا اقتباس = غير متحقق.**

## قاعدة الجاهزية
`ready_ar` بتتقاس من **ملفات البناء في جذر المستودع** (`pyproject.toml` · `package.json` · `Dockerfile` · `build.gradle` · `go.mod` · `Cargo.toml` …) — **مش من الـREADME**. الـREADME بيكدب كتير.

## حقول `tools.json`
| الحقل | معناه | مصدره |
|---|---|---|
| `category` · `repo` · `url` | المجلد والمستودع | اختيار + API |
| `role_ar` · `enables_ar` · `compose_ar` | بتعمل إيه · بتفتح إيه · تتركب إزاي | **مكتوبة بإيد** (`role_source`/`analysis_source: authored`) |
| `license_spdx` · `license_file` | الرخصة وملفها | API (`/license` · قائمة الجذر) |
| `last_commit` · `archived` · `stars` | آخر كوميت · أرشيف · نجوم | API |
| `manifests` · `ready_ar` | ملفات البناء والجاهزية | API (قائمة الجذر) |
| `needs[]` | المطلوب للتشغيل + `source_quote` | README الخام |
| `verified_at` · `source` · `unverified` | وقت القياس · مصدره · الناقص | سكربت القياس |

## خطوات إضافة أداة
```bash
# ١) قِس: /repos · /license · /commits?per_page=1 · /contents (الجذر) · README الخام
# ٢) اكتب صفها في tools.json بالحقول فوق
# ٣) أعِد التوليد
python3 build-docs.py
# ٤) تحقق
./verify.sh
# ٥) ارفع على فرع review/... وافتح PR — مفيش كوميت على main
```

## لو `verify.sh` قال MISMATCH
معناه GitHub اتغيّر بعد تاريخ القياس، مش إن السكربت بايظ. حدّث القيمة بمصدرها، أعِد التوليد، واذكر التغيير في `CHANGELOG.md`.
