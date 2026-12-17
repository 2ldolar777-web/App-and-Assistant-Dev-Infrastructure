# التحليل — كل رقم مقيس، وكل ادعاء معاه اقتباسه

**آخر دورة قياس: `2026-12-17T20:24:44Z`.** المصدر: GitHub REST API v3: /repos · /license · /commits?per_page=1 · /contents (الجذر) · README الخام.

**العدد: ١٢٧ أداة** — Agents ٣٢ · Android ٢٦ · Backend ٣١ · DevOps ٣٨.

**الشرط:** فيه ملف رخصة (مفتوح المصدر) · مش مؤرشف · آخر كوميت خلال ٣٦٥ يوم · نصّه مايقولش إنه محتاج دفع.

**قاعدة الاقتباس:** أي حقل «محتاجة إيه» معاه `source_quote` بنصه من README المستودع. حقل بلا اقتباس = غير متحقق.

**قاعدة الجاهزية:** «جاهزة إزاي» مقيسة من ملفات البناء في جذر المستودع (`pyproject.toml` · `package.json` · `Dockerfile` · `build.gradle`…) — **مش من الـREADME**.

> الجدول ده مولَّد من `tools.json` بـ`python3 build-docs.py`. متعدّلوش بإيد.

## Agents — أطر بناء المساعدين · الذاكرة · RAG · الأدوات · التقييم

**٣٢ أداة.**

**التحليل**

| الأداة | بتعمل إيه | بتفتح إيه | تتركب إزاي |
|---|---|---|---|
| [instructor](https://github.com/567-labs/instructor) | مخرجات منظمة من الموديل بـPydantic | مخرجات JSON منظمة بمخطط Pydantic | مع أي موديل، وجوه fastapi |
| [agno](https://github.com/agno-agi/agno) | إطار وكلاء خفيف بأدوات وذاكرة | وكيل خفيف بأدوات وذاكرة وتخزين | مع أي مزوّد، والواجهة على streamlit أو gradio |
| [phoenix](https://github.com/Arize-ai/phoenix) | مراقبة وتقييم تطبيقات LLM | مراقبة وتجارب وتقييم بصري | مع openllmetry للتتبّع |
| [litellm](https://github.com/BerriAI/litellm) | واجهة واحدة لكل مزوّدي الموديلات | واجهة موحّدة لكل المزوّدين + تحكم تكلفة | تحت أي إطار: langchain أو crewai أو agno |
| [chroma](https://github.com/chroma-core/chroma) | قاعدة متجهات خفيفة محلية | قاعدة متجهات محلية بسطر واحد | تحت langchain أو llama_index |
| [opik](https://github.com/comet-ml/opik) | تتبّع وتقييم وتجارب للـLLM | تتبّع وتجارب وتقييم للـLLM | مع أي إطار LLM |
| [deepeval](https://github.com/confident-ai/deepeval) | اختبارات تقييم للـLLM جوه CI | اختبارات تقييم في CI ببوابة نجاح/فشل | مع pytest وactions/runner |
| [crewAI](https://github.com/crewAIInc/crewAI) | تنسيق فريق وكلاء على مهمة واحدة | فريق وكلاء بأدوار على مهمة واحدة | فوق litellm للموديلات، وتقييمه بـragas أو deepeval |
| [haystack](https://github.com/deepset-ai/haystack) | خطوط RAG وبحث جاهزة للإنتاج | خطوط بحث وRAG جاهزة للإنتاج | مع qdrant مخزن، وfastapi للنشر |
| [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | بيسلاينات قياسية لتقييم الموديلات | أرقام قياسية لمقارنة الموديلات | مع vllm أو ollama محليًا |
| [adk-python](https://github.com/google/adk-python) | إطار وكلاء من جوجل | إطار وكلاء جوجل بأدوات وجلسات | مع Gemini، وfastapi للنشر |
| [guardrails](https://github.com/guardrails-ai/guardrails) | تحقق من مخرجات الموديل بقواعد | قواعد تحقق على مخرجات الموديل | حول أي وكيل قبل ما الرد يطلع |
| [smolagents](https://github.com/huggingface/smolagents) | وكلاء بكتابة كود بأقل سطور | وكلاء بكتابة كود بأقل سطور | مع أي موديل، وساندبوكس للتنفيذ |
| [langchain](https://github.com/langchain-ai/langchain) | بناء سلاسل أدوات وموديلات ببايثون | خط أنابيب كامل: موديل + أدوات + ذاكرة في كود واحد | يتركب على أي مزوّد عبر litellm، والذاكرة على pgvector أو chroma |
| [langgraph](https://github.com/langchain-ai/langgraph) | وكلاء بحالة ورسم بياني للخطوات | وكلاء بحالة: فروع وحلقات واستئناف بعد الفشل | فوق langchain، والتتبّع على langfuse |
| [langfuse](https://github.com/langfuse/langfuse) | تتبّع وإدارة برومتات وتقييم | تتبّع كل نداء وتكلفته + إدارة برومتات | يتركب على أي إطار بـSDK أو OTEL |
| [letta](https://github.com/letta-ai/letta) | وكيل بذاكرة طويلة (MemGPT سابقًا) | وكيل بذاكرة طويلة وإدارة سياق | مع postgres للتخزين، وlitellm للموديل |
| [mem0](https://github.com/mem0ai/mem0) | طبقة ذاكرة دائمة للوكيل | ذاكرة دائمة للوكيل بين الجلسات | مع qdrant أو chroma كمخزن |
| [semantic-kernel](https://github.com/microsoft/semantic-kernel) | إطار مايكروسوفت لدمج الموديلات في الكود | دمج موديلات وأدوات في C# وPython | مع pgvector للذاكرة، وأي مزوّد عبر litellm |
| [milvus](https://github.com/milvus-io/milvus) | قاعدة متجهات للأحجام الكبيرة | متجهات بمليارات الصفوف | docker أو helm، ومع أي إطار RAG |
| [modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol) | مواصفة MCP لربط الوكيل بالأدوات | مواصفة ربط الوكيل بالأدوات (MCP) | كل عميل وسيرفر MCP بيتبعها |
| [Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) |  |  |  |
| [openai-agents-python](https://github.com/openai/openai-agents-python) | إطار وكلاء رسمي من OpenAI بـhandoffs | وكلاء بـhandoffs وأدوات بسيطة | محتاج مفتاح مزوّد، والتتبّع على langfuse |
| [pgvector](https://github.com/pgvector/pgvector) | بحث متجهات جوّه Postgres | بحث متجهات جوّه نفس قاعدة البيانات | مع postgres وsqlalchemy — من غير خدمة زيادة |
| [promptfoo](https://github.com/promptfoo/promptfoo) | اختبار ومقارنة برومتات بفيكتورات | اختبار برومتات ومقارنة موديلات بفيكتورات | في CI على actions/runner |
| [pydantic-ai](https://github.com/pydantic/pydantic-ai) | وكلاء بأنواع وتحقق من المخرجات | وكلاء بمخرجات مضمونة النوع | مع fastapi لتقديم الوكيل كـAPI |
| [qdrant](https://github.com/qdrant/qdrant) | قاعدة متجهات للبحث الدلالي | بحث متجهات سريع بمستوى إنتاج | مع fastapi كخدمة، وأي إطار RAG |
| [llama_index](https://github.com/run-llama/llama_index) | فهرسة مستندات والبحث جواها (RAG) | RAG: فهرسة مستنداتك وسؤالها بمصادر | مع chroma أو qdrant كمخزن متجهات |
| [dspy](https://github.com/stanfordnlp/dspy) | تحسين البرومتات والخطوط تلقائيًا | تحسين البرومت والخط تلقائيًا من أمثلة | مع أي موديل، والقياس على lm-evaluation-harness |
| [openllmetry](https://github.com/traceloop/openllmetry) | تتبّع OpenTelemetry لتطبيقات LLM | تتبّع OpenTelemetry لأي تطبيق LLM | مع jaeger أو grafana للعرض |
| [ragas](https://github.com/vibrantlabsai/ragas) |  |  |  |
| [weaviate](https://github.com/weaviate/weaviate) | قاعدة متجهات ببحث هجين | بحث هجين (نص + متجه) بمخطط | مع llama_index، وdocker للتشغيل |

**التحقق والجاهزية**

| الأداة | جاهزة إزاي (من ملفات البناء) | محتاجة إيه (بالاقتباس) | جارح: تستخدم؟ · فين | الرخصة · ملفها | آخر كوميت | ★ |
|---|---|---|---|---|---|---|
| instructor | pip · pip | مفتاح API: «Instructor](https://python.useinstructor.com/installation/) …» · حساب/تسجيل: «team, adding typed tools, replayable datasets, evals, and pr…» | yes · tools | `MIT` · `LICENSE` | 2026-11-26 | 14200 |
| agno | [غير متحقق] | مفيش إشارة في README | yes · tools | `Apache-2.0` · `LICENSE` | 2026-12-17 | 43537 |
| phoenix | docker · docker compose · بناء من المصدر (make) · pip | GPU: «| | <img src="https://unpkg.com/@lobehub/icons-static-png@la…» · تشغيل ذاتي (self-host): «your local machine, a containerized deployment, or in the cl…» | yes · eval | غير مصنّفة آليًا · `LICENSE` | 2026-12-17 | 12705 |
| litellm | بناء من المصدر (make) · pip | مفتاح API: «llm` ```python from litellm import completion import os os.e…» · GPU: «tellm.ai/docs/providers/nscale) | ✅ | ✅ | ✅ | | | | | | | | …» · حساب/تسجيل: «irtual keys, spend tracking, guardrails, load balancing, and…» · تشغيل ذاتي (self-host): «</p> <p align="center">Open Source AI Gateway for 100+ LLMs.…» | yes · tools / backend | غير مصنّفة آليًا · `LICENSE` | 2026-12-17 | 65231 |
| chroma | cargo · docker · docker compose · pip · pip | مفيش إشارة في README | yes · memory | `Apache-2.0` · `LICENSE` | 2026-11-28 | 29902 |
| opik | بناء من المصدر (make) | مفتاح API: «you for your Opik server address (for self-hosted instances)…» · حساب/تسجيل: «prove prompts and agents. - **Production-Ready Monitoring**:…» · تشغيل ذاتي (self-host): «_opik_link&utm_campaign=opik">Comet</a>. Apache-2.0 licensed…» · بيذكر خطة مدفوعة: «| Enterprise only for Weave itself | Yes, core | Enterprise …» | yes · eval | `Apache-2.0` · `LICENSE` | 2026-12-17 | 23653 |
| deepeval | pip | مفتاح API: «` Follow the instructions in the CLI to create an account, c…» · حساب/تسجيل: «al works with **Python>=3.10+**. ``` pip install -U deepeval…» | yes · eval | `Apache-2.0` · `LICENSE.md` | 2026-12-15 | 20307 |
| crewAI | pip | مفتاح API: «ew, set the required keys in your `.env` file: - Your model …» · تشغيل ذاتي (self-host): «to ensure uninterrupted operation and quick resolution of is…» | yes · tools | `MIT` · `LICENSE` | 2026-12-17 | 61993 |
| haystack | pip | GPU: «ps://www.meta.com/about), [Databricks](https://www.databrick…» · تشغيل ذاتي (self-host): «de templates, and scale securely with deployment guides for …» | yes · memory / tools | `Apache-2.0` · `LICENSE` | 2026-12-17 | 27259 |
| lm-evaluation-harness | pip | مفتاح API: «sted inference servers. To call a hosted model, use: ```bash…» · GPU: «7628290), and is used internally by dozens of organizations …» · حساب/تسجيل: «ess runs. First, head to [hub.zenoml.com](https://hub.zenoml…» · تشغيل ذاتي (self-host): «hope to implement support for the most commonly used perform…» | yes · eval | `MIT` · `LICENSE.md` | 2026-12-16 | 14690 |
| adk-python | pip | مفيش إشارة في README | yes · tools | `Apache-2.0` · `LICENSE` | 2026-12-17 | 22700 |
| guardrails | بناء من المصدر (make) · pip | مفتاح API: «"http://localhost:8000/guards/two-word-guard/openai/v1/" os.…» | yes · tools / eval | `Apache-2.0` · `LICENSE` | 2026-08-26 | 7698 |
| smolagents | docker · بناء من المصدر (make) · pip | مفتاح API: «model_id="anthropic/claude-4-sonnet-latest", temperature=0.2…» · GPU: «ml-org/gpt-oss-20b-GGUF:MXFP4") ``` </details> <details> <su…» · تشغيل ذاتي (self-host): «sandboxes, simplest to set up - [Docker](https://www.docker.…» | yes · tools | `Apache-2.0` · `LICENSE` | 2026-12-17 | 30871 |
| langchain | [غير متحقق] | مفيش إشارة في README | yes · tools | `MIT` · `LICENSE` | 2026-12-17 | 150911 |
| langgraph | بناء من المصدر (make) | مفيش إشارة في README | yes · tools | `MIT` · `LICENSE` | 2026-12-17 | 46455 |
| langfuse | docker compose · npm | حساب/تسجيل: «and model, and record every call as a Langfuse trace. - [Met…» · تشغيل ذاتي (self-host): «loud</strong> </a> · <a href="https://langfuse.com/self-host…» · بيذكر خطة مدفوعة: «### Langfuse Cloud Managed deployment by the Langfuse team, …» | yes · eval | غير مصنّفة آليًا · `LICENSE` | 2026-12-17 | 38763 |
| letta | [غير متحقق] | تشغيل ذاتي (self-host): «tive terminal UI: ```bash letta ``` Run the App Server for l…» | yes · memory | `Apache-2.0` · `LICENSE` | 2026-10-18 | 25759 |
| mem0 | بناء من المصدر (make) · pip | مفتاح API: «art"></a> ### Sign up as an agent AI agents can mint a worki…» · حساب/تسجيل: «n user behavior ## 🚀 Quickstart Guide <a name="quickstart"><…» · تشغيل ذاتي (self-host): «an agent](https://docs.mem0.ai/platform/agent-signup). | | L…» | yes · memory | `Apache-2.0` · `LICENSE` | 2026-12-16 | 70640 |
| semantic-kernel | [غير متحقق] | مفتاح API: «ariable for your AI Services: **Azure OpenAI:** ```bash expo…» · GPU: «i-services/openai-service), [Hugging Face](https://huggingfa…» · بيذكر خطة مدفوعة: «nnectors.ai.open_ai import AzureChatCompletion, OpenAIChatCo…» | yes · tools | `MIT` · `LICENSE` | 2026-12-15 | 28889 |
| milvus | docker compose · go · بناء من المصدر (make) | مفتاح API: «_or_zilliz_cloud>", token="<username_and_password_or_zilliz_…» · GPU: «ritten in Go and C++, Milvus implements hardware acceleratio…» | yes · memory | `Apache-2.0` · `LICENSE` | 2026-12-17 | 46900 |
| modelcontextprotocol | npm | مفيش إشارة في README | yes · tools | غير مصنّفة آليًا · `LICENSE` | 2026-12-17 | 9950 |
| Guardrails | cargo · docker · بناء من المصدر (make) · npm · pip | مفتاح API: «port agent's proposed refund against a $500 limit, without a…» · GPU: «# NVIDIA NeMo Guardrails Library [![License](https://img.shi…» | yes · tools / eval | غير مصنّفة آليًا · `LICENCES-3rd-party` | 2026-12-16 | 7711 |
| openai-agents-python | بناء من المصدر (make) · pip | مفتاح API: «st agents The SDK supports four primary ways to run agents. …» | yes · tools | `MIT` · `LICENSE` | 2026-12-17 | 31327 |
| pgvector | docker · بناء من المصدر (make) | مفيش إشارة في README | yes · memory | غير مصنّفة آليًا · `LICENSE` | 2026-12-17 | 24052 |
| promptfoo | docker · npm | مفتاح API: «to run any command without installing. Most LLM providers re…» | yes · eval | `MIT` · `LICENSE` | 2026-12-17 | 28555 |
| pydantic-ai | بناء من المصدر (make) · pip | مفتاح API: «antic.dev/docs/ai/harness/), and tell it what you'd like to …» · حساب/تسجيل: «https://pydantic.dev/pricing/) that needs no credit card, an…» · بيذكر خطة مدفوعة: «-prices](https://github.com/pydantic/genai-prices), which ke…» | yes · tools | `MIT` · `LICENSE` | 2026-12-17 | 21754 |
| qdrant | cargo · docker | GPU: «CPU x86-x64 and Neon architectures to deliver better perform…» · بيذكر خطة مدفوعة: «managed **[Qdrant Cloud](https://cloud.qdrant.io/)** ⛅ inclu…» | yes · memory | `Apache-2.0` · `LICENSE` | 2026-12-15 | 36072 |
| llama_index | بناء من المصدر (make) · pip | مفتاح API: «source=github&utm_campaign=2026--)** — Create an account and…» · حساب/تسجيل: «G). You can use it with the LlamaIndex framework or standalo…» | yes · memory / tools | `MIT` · `LICENSE` | 2026-12-16 | 53285 |
| dspy | pip | مفيش إشارة في README | yes · eval | `MIT` · `LICENSE` | 2026-12-17 | 39566 |
| openllmetry | npm | مفيش إشارة في README | yes · eval | `Apache-2.0` · `LICENSE` | 2026-12-17 | 7583 |
| ragas | بناء من المصدر (make) · pip | مفتاح API: «"__main__": asyncio.run(main()) ``` > **Note**: Make sure yo…» | yes · eval | `Apache-2.0` · `LICENSE` | 2026-11-14 | 16626 |
| weaviate | docker · docker compose · go · بناء من المصدر (make) · pip | مفيش إشارة في README | yes · memory | غير مصنّفة آليًا · `LICENSE` | 2026-12-17 | 16999 |

## Android — كوتلن · Compose · بناء · اختبار

**٢٦ أداة.**

**التحليل**

| الأداة | بتعمل إيه | بتفتح إيه | تتركب إزاي |
|---|---|---|---|
| [Operit](https://github.com/AAswordman/Operit) |  | وكيل على أندرويد بأدوات وMCP | بيشتغل كتطبيق ويربط أدوات عبر MCP |
| [androidx](https://github.com/androidx/androidx) | مكتبات أندرويد الرسمية (Compose وغيرها) | مكتبات أندرويد الرسمية: Compose وLifecycle وRoom | أساس أي تطبيق، مع gradle |
| [media](https://github.com/androidx/media) | تشغيل وسائط (ExoPlayer سابقًا) | تشغيل صوت وفيديو جوه التطبيق | مع Compose |
| [appium](https://github.com/appium/appium) | أتمتة اختبار تطبيقات الموبايل | أتمتة اختبار التطبيق على أجهزة حقيقية | مع محاكي أندرويد في CI |
| [coil](https://github.com/coil-kt/coil) | تحميل صور غير متزامن لـCompose | تحميل صور غير متزامن لـCompose | مع okhttp للكاش |
| [detekt](https://github.com/detekt/detekt) | تحليل ساكن لقواعد كوتلن | قواعد جودة لكوتلن | في CI مع gradle |
| [fastlane](https://github.com/fastlane/fastlane) | أتمتة بناء ونشر التطبيق | بناء وتوقيع ونشر آلي | مع gradle وCI |
| [android-emulator-container-scripts](https://github.com/google/android-emulator-container-scripts) | تشغيل محاكي أندرويد في Docker | محاكي أندرويد في Docker للـCI | مع appium وgradle |
| [dagger](https://github.com/google/dagger) | حقن تبعيات مُحقَّق وقت البناء | حقن تبعيات مُتحقَّق وقت البناء | مع gradle وksp |
| [ksp](https://github.com/google/ksp) | معالجة رموز كوتلن بدل kapt | توليد كود وقت البناء بدل kapt | مع Room وMoshi وDagger |
| [gradle](https://github.com/gradle/gradle) | نظام البناء | نظام البناء والاعتماديات | أساس كل مشروع أندرويد |
| [koin](https://github.com/InsertKoinIO/koin) | حقن تبعيات خفيف لكوتلن | حقن تبعيات بسيط وقت التشغيل | مع Compose وViewModel |
| [kotlin](https://github.com/JetBrains/kotlin) |  |  |  |
| [junit-framework](https://github.com/junit-team/junit-framework) |  |  |  |
| [kotlinx.coroutines](https://github.com/Kotlin/kotlinx.coroutines) | التزامن غير المتزامن في كوتلن | تزامن غير متزامن بدون callbacks | مع أي مكتبة شبكة أو قاعدة بيانات |
| [ktlint](https://github.com/ktlint/ktlint) |  |  |  |
| [okhttp](https://github.com/lysine-dev/okhttp) |  |  |  |
| [retrofit](https://github.com/lysine-dev/retrofit) |  |  |  |
| [mockito](https://github.com/mockito/mockito) | mocking لوحدات جافا وأندرويد | mocking لجافا وأندرويد | مع junit5 |
| [mockk](https://github.com/mockk/mockk) | mocking لكوتلن | mocking بكوتلن في الاختبارات | مع junit5 |
| [robolectric](https://github.com/robolectric/robolectric) | اختبارات أندرويد على الـJVM | اختبارات أندرويد على الـJVM بسرعة | مع junit5 |
| [mobile-ai-agents](https://github.com/salmanashraf/mobile-ai-agents) |  | نظام وكلاء يخطّط ويبني ويراجع ويختبر ويصدر تطبيق موبايل | مع محاكي أو جهاز، والموديل خارجي |
| [leakcanary](https://github.com/square/leakcanary) | كشف تسريب الذاكرة | كشف تسريب الذاكرة أثناء التطوير | مع debug build |
| [moshi](https://github.com/square/moshi) | JSON لموديلات كوتلن | JSON لموديلات كوتلن | مع retrofit وksp |
| [Conzyx](https://github.com/sunmughan/Conzyx) |  | IDE موبايل بـterminal لينكس وفرق وكلاء | على أندرويد بدون روت |
| [NeLuaJ](https://github.com/znzsofficial/NeLuaJ) |  | IDE لوا على أندرويد بوكيل برمجة وMCP | بيشتغل على الجهاز نفسه بلا كمبيوتر |

**التحقق والجاهزية**

| الأداة | جاهزة إزاي (من ملفات البناء) | محتاجة إيه (بالاقتباس) | جارح: تستخدم؟ · فين | الرخصة · ملفها | آخر كوميت | ★ |
|---|---|---|---|---|---|---|
| Operit | gradle · npm | GPU: «26-03-18**: Added character group chat, AI self-configuratio…» | needs_device · android-app | `LGPL-3.0` · `LICENSE` | 2026-12-10 | 10249 |
| androidx | gradle | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE.txt` | 2026-12-17 | 6169 |
| media | gradle | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE` | 2026-09-08 | 3129 |
| appium | npm | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE` | 2026-12-17 | 22351 |
| coil | gradle | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE.txt` | 2026-12-17 | 11980 |
| detekt | gradle | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE` | 2026-12-16 | 7141 |
| fastlane | ruby | مفيش إشارة في README | yes · android-app | `MIT` · `LICENSE` | 2026-12-14 | 42662 |
| android-emulator-container-scripts | pip | GPU: «> --publish 5555:5555/tcp <docker-image-id> > ``` ### Runnin…» | yes · android-app | `Apache-2.0` · `LICENSE` | 2026-10-06 | 2122 |
| dagger | [غير متحقق] | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE.txt` | 2026-12-17 | 17691 |
| ksp | gradle | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE` | 2026-12-16 | 3478 |
| gradle | gradle | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE` | 2026-12-17 | 18977 |
| koin | [غير متحقق] | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE` | 2026-12-11 | 10030 |
| kotlin | gradle | [غير متحقق] | yes · android-app | غير مصنّفة آليًا · `license/ (مجلد)` | 2026-12-17 | 53808 |
| junit-framework | gradle | مفيش إشارة في README | yes · android-app | `EPL-2.0` · `LICENSE.md` | 2026-12-17 | 7069 |
| kotlinx.coroutines | gradle | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE.txt` | 2026-12-01 | 13824 |
| ktlint | gradle | مفيش إشارة في README | yes · android-app | `MIT` · `LICENSE` | 2026-12-17 | 6803 |
| okhttp | gradle | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE.txt` | 2026-12-07 | 47140 |
| retrofit | gradle | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE.txt` | 2026-12-16 | 43939 |
| mockito | gradle | بيذكر خطة مدفوعة: «enterprise Available as part of the [Tidelift](https://tidel…» | yes · android-app | `MIT` · `LICENSE` | 2026-12-08 | 15449 |
| mockk | gradle | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE` | 2026-12-17 | 5768 |
| robolectric | gradle | مفيش إشارة في README | yes · android-app | غير مصنّفة آليًا · `LICENSE` | 2026-12-16 | 6126 |
| mobile-ai-agents | npm | مفيش إشارة في README | needs_device · android-app | `MIT` · `LICENSE` | 2026-12-16 | 41 |
| leakcanary | gradle | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE.txt` | 2026-12-15 | 30021 |
| moshi | gradle | مفيش إشارة في README | yes · android-app | `Apache-2.0` · `LICENSE.txt` | 2026-12-10 | 10167 |
| Conzyx | gradle | حساب/تسجيل: «ls merge into the main branch. - **Team Studio UI:** Dedicat…» | needs_device · android-app | `MIT` · `LICENSE` | 2026-12-16 | 9 |
| NeLuaJ | gradle | مفيش إشارة في README | needs_device · android-app | `Apache-2.0` · `LICENSE` | 2026-12-15 | 37 |

## Backend — APIs · طوابير · تخزين

**٣١ أداة.**

**التحليل**

| الأداة | بتعمل إيه | بتفتح إيه | تتركب إزاي |
|---|---|---|---|
| [kafka](https://github.com/apache/kafka) | بث أحداث موزّع | بث أحداث وطوابير كبيرة | مع k8s والمراقبة |
| [celery](https://github.com/celery/celery) | مهام خلفية وطوابير ببايثون | مهام خلفية موزّعة ببايثون | مع redis أو rabbitmq |
| [drizzle-orm](https://github.com/drizzle-team/drizzle-orm) | ORM بـTypeScript مع أنواع | ORM بـTypeScript بأنواع كاملة | مع postgres وnest أو hono |
| [express](https://github.com/expressjs/express) | إطار HTTP خفيف لـNode | HTTP خفيف وسريع لـNode | مع أي قاعدة وmiddleware |
| [fastapi](https://github.com/fastapi/fastapi) | API ببايثون بمخطط OpenAPI تلقائي | API ببايثون + توثيق OpenAPI تلقائي | مع uvicorn وpydantic |
| [gin](https://github.com/gin-gonic/gin) | إطار HTTP في Go | HTTP عالي الأداء في Go | مع postgres |
| [fiber](https://github.com/gofiber/fiber) | إطار HTTP سريع في Go | HTTP سريع في Go بواجهة زي express | مع أي قاعدة |
| [grpc](https://github.com/grpc/grpc) | RPC عالي الأداء | RPC سريع بين الخدمات | مع protobuf وأي لغة |
| [graphql-engine](https://github.com/hasura/graphql-engine) | GraphQL فوق قاعدة البيانات | GraphQL تلقائي فوق قاعدة البيانات | مع postgres |
| [hono](https://github.com/honojs/hono) | إطار HTTP سريع لأي بيئة JS | HTTP سريع يشتغل على أي runtime | مع node أو Cloudflare Workers |
| [keycloak](https://github.com/keycloak/keycloak) | مصادقة وSSO | مصادقة وSSO وOIDC جاهز | أمام أي API |
| [uvicorn](https://github.com/Kludex/uvicorn) |  |  |  |
| [litestar](https://github.com/litestar-org/litestar) | إطار API ببايثون | إطار API ببايثون عالي الأداء | مع pydantic |
| [meilisearch](https://github.com/meilisearch/meilisearch) | بحث نصي فوري | بحث فوري بجودة عالية | مع fastapi كخدمة بحث |
| [nats-server](https://github.com/nats-io/nats-server) | ناقل رسائل خفيف | ناقل رسائل pub/sub خفيف | مع taskiq وأي خدمة |
| [nest](https://github.com/nestjs/nest) | إطار Node منظم بالوحدات | باكند Node منظم بالوحدات والحقن | مع prisma أو drizzle |
| [kratos](https://github.com/ory/kratos) | إدارة هوية ومصادقة | هوية ومصادقة قابلة للتخصيص | مع أي API عبر OIDC |
| [postgres](https://github.com/postgres/postgres) | قاعدة بيانات علائقية | قاعدة علائقية موثوقة | مع pgvector للبحث المتجهي |
| [orm](https://github.com/prisma/orm) |  |  |  |
| [pydantic](https://github.com/pydantic/pydantic) | تحقق من البيانات بالأنواع | تحقق وتحويل بيانات بالأنواع | أساس fastapi وinstructor |
| [quarkus](https://github.com/quarkusio/quarkus) | جافا سريع البدء للسحابة | جافا سريع البدء للـcontainers | مع k8s |
| [rabbitmq-server](https://github.com/rabbitmq/rabbitmq-server) | وسيط رسائل بطوابير | طوابير رسائل بضمانات تسليم | مع celery |
| [redis](https://github.com/redis/redis) | تخزين مؤقت وطوابير سريعة | كاش وطوابير ومعدلات | مع celery أو taskiq |
| [spring-boot](https://github.com/spring-projects/spring-boot) | إطار جافا للإنتاج | باكند جافا متكامل للإنتاج | مع postgres وkafka |
| [sqlalchemy](https://github.com/sqlalchemy/sqlalchemy) | ORM وقاعدة بيانات ببايثون | ORM ومخططات قاعدة بيانات | مع postgres أو pgvector |
| [supabase](https://github.com/supabase/supabase) | Postgres + مصادقة + تخزين جاهز | Postgres + مصادقة + تخزين + API جاهز | باكند كامل بسرعة |
| [supertokens-core](https://github.com/supertokens/supertokens-core) | مصادقة جلسات جاهزة | جلسات ومصادقة self-host جاهزة | مع express أو fastapi |
| [taskiq](https://github.com/taskiq-python/taskiq) | مهام غير متزامنة ببايثون | مهام غير متزامنة حديثة ببايثون | مع redis أو nats |
| [temporal](https://github.com/temporalio/temporal) | تنسيق سير عمل طويل الأمد | سير عمل طويل الأمد بمقاومة فشل | مع أي خدمة وقاعدة |
| [typesense](https://github.com/typesense/typesense) | بحث وتوصيات سريع | بحث وتوصيات سريع | بديل meilisearch |
| [valkey](https://github.com/valkey-io/valkey) | بديل مفتوح لريديس | بديل مفتوح لريديس بنفس البروتوكول | مكان redis من غير تغيير كود |

**التحقق والجاهزية**

| الأداة | جاهزة إزاي (من ملفات البناء) | محتاجة إيه (بالاقتباس) | جارح: تستخدم؟ · فين | الرخصة · ملفها | آخر كوميت | ★ |
|---|---|---|---|---|---|---|
| kafka | gradle | مفيش إشارة في README | yes · backend | `Apache-2.0` · `LICENSE` | 2026-12-17 | 34496 |
| celery | بناء من المصدر (make) · pip · pip | بيذكر خطة مدفوعة: «le. For enterprise ============== Available as part of the T…» | yes · backend | غير مصنّفة آليًا · `LICENSE` | 2026-12-13 | 29381 |
| drizzle-orm | npm | مفيش إشارة في README | yes · backend | `Apache-2.0` · `LICENSE` | 2026-11-13 | 36566 |
| express | npm | [غير متحقق] | yes · backend | `MIT` · `LICENSE` | 2026-11-02 | 69754 |
| fastapi | pip | مفيش إشارة في README | yes · backend | `MIT` · `LICENSE` | 2026-12-17 | 105503 |
| gin | go · بناء من المصدر (make) | مفيش إشارة في README | yes · backend | `MIT` · `LICENSE` | 2026-12-14 | 89732 |
| fiber | go · بناء من المصدر (make) | مفيش إشارة في README | yes · backend | `MIT` · `LICENSE` | 2026-12-17 | 40931 |
| grpc | بناء من المصدر (CMake) · composer · بناء من المصدر (make) · pip · pip · ruby | حساب/تسجيل: «experiencing issues with gRPC. ## Performance See the [Perfo…» | yes · backend | `Apache-2.0` · `LICENSE` | 2026-12-17 | 45507 |
| graphql-engine | بناء من المصدر (make) | مفيش إشارة في README | yes · backend | `Apache-2.0` · `LICENSE` | 2026-12-17 | 32122 |
| hono | npm | مفيش إشارة في README | yes · backend | `MIT` · `LICENSE` | 2026-12-14 | 33421 |
| keycloak | maven | مفيش إشارة في README | yes · backend | `Apache-2.0` · `LICENSE.txt` | 2026-12-17 | 38422 |
| uvicorn | pip | مفيش إشارة في README | yes · backend | `BSD-3-Clause` · `LICENSE.md` | 2026-12-17 | 11222 |
| litestar | بناء من المصدر (make) · pip | مفيش إشارة في README | yes · backend | `MIT` · `LICENSE` | 2026-12-17 | 8617 |
| meilisearch | cargo · docker | مفتاح API: «start), then create a project and pick a region. Your projec…» · تشغيل ذاتي (self-host): «ain. The engine is open source under the MIT license, so you…» | yes · backend | غير مصنّفة آليًا · `LICENSE` | 2026-12-17 | 60242 |
| nats-server | go | تشغيل ذاتي (self-host): «e implementations](https://nats.io/download/), and its serve…» | yes · backend | `Apache-2.0` · `LICENSE` | 2026-12-17 | 21375 |
| nest | npm | [غير متحقق] | yes · backend | `MIT` · `LICENSE` | 2026-12-17 | 77235 |
| kratos | go · بناء من المصدر (make) · npm | حساب/تسجيل: «ratos/discussions">Discussions</a> · <a href="https://www.or…» · تشغيل ذاتي (self-host): «y Kratos on the Ory Network](#use-ory-kratos-on-the-ory-netw…» · بيذكر خطة مدفوعة: «ive APIs compatible with the open source servers - Fair, usa…» | yes · backend | `Apache-2.0` · `LICENSE` | 2026-07-29 | 14053 |
| postgres | بناء من المصدر (make) | مفيش إشارة في README | yes · backend | غير مصنّفة آليًا · `COPYRIGHT` | 2026-12-17 | 23222 |
| orm | npm | مفيش إشارة في README | yes · backend | `Apache-2.0` · `LICENSE` | 2026-12-17 | 47829 |
| pydantic | بناء من المصدر (make) · pip | مفيش إشارة في README | yes · backend | `MIT` · `LICENSE` | 2026-12-17 | 29960 |
| quarkus | maven | مفيش إشارة في README | yes · backend | `Apache-2.0` · `LICENSE` | 2026-12-17 | 16036 |
| rabbitmq-server | بناء من المصدر (make) | مفيش إشارة في README | yes · backend | غير مصنّفة آليًا · `LICENSE` | 2026-12-17 | 14012 |
| redis | بناء من المصدر (make) | مفيش إشارة في README | yes · backend | غير مصنّفة آليًا · `LICENSE.txt` | 2026-12-17 | 78026 |
| spring-boot | gradle | [غير متحقق] | yes · backend | `Apache-2.0` · `LICENSE` | 2026-12-17 | 81961 |
| sqlalchemy | pip · pip | مفيش إشارة في README | yes · backend | `MIT` · `LICENSE` | 2026-12-17 | 12357 |
| supabase | بناء من المصدر (make) · npm | حساب/تسجيل: «Embeddings Toolkit. [Docs](https://supabase.com/docs/guides/…» · تشغيل ذاتي (self-host): «p and start using Supabase without installing anything. You …» · بيذكر خطة مدفوعة: «QL. [Docs](https://supabase.com/docs/guides/graphql) - [x] R…» | yes · backend | `Apache-2.0` · `LICENSE` | 2026-12-17 | 116098 |
| supertokens-core | gradle | حساب/تسجيل: «tokens and renders login UI widgets 2. Backend SDK: Provides…» · تشغيل ذاتي (self-host): «e used for free, forever, with no limits on the number of us…» · بيذكر خطة مدفوعة: «ee the demo app. - Please visit [our website](https://supert…» | yes · backend | غير مصنّفة آليًا · `LICENSE.md` | 2026-12-11 | 15339 |
| taskiq | npm · pip | مفيش إشارة في README | yes · backend | `MIT` · `LICENSE` | 2026-11-24 | 2397 |
| temporal | go · بناء من المصدر (make) | مفيش إشارة في README | yes · backend | `MIT` · `LICENSE` | 2026-12-17 | 25137 |
| typesense | بناء من المصدر (CMake) | مفتاح API: «transcribe (via Whisper model) and provide search results. -…» | yes · backend | `GPL-3.0` · `LICENSE.txt` | 2026-12-14 | 27256 |
| valkey | بناء من المصدر (CMake) · بناء من المصدر (make) | حساب/تسجيل: «](src/unit/README.md). ## Performance monitoring Valkey Perf…» | yes · backend | `BSD-3-Clause` · `COPYING` | 2026-12-17 | 28076 |

## DevOps — CI/CD · مراقبة · أسرار

**٣٨ أداة.**

**التحليل**

| الأداة | بتعمل إيه | بتفتح إيه | تتركب إزاي |
|---|---|---|---|
| [runner](https://github.com/actions/runner) | مشغّل GitHub Actions | تشغيل الـjobs على أجهزة تخصك | مع أي workflow |
| [ansible](https://github.com/ansible/ansible) | إدارة إعدادات بدون وكيل | إعداد خوادم بدون وكيل | مع أي VPS |
| [trivy](https://github.com/aquasecurity/trivy) | فحص ثغرات الصور والملفات | فحص ثغرات الصور والملفات | في CI |
| [argo-cd](https://github.com/argoproj/argo-cd) | نشر GitOps لـKubernetes | نشر GitOps من المستودع | مع k8s وhelm |
| [server](https://github.com/bitwarden/server) | مدير كلمات سر self-hosted | مدير كلمات سر self-hosted | للفريق |
| [caddy](https://github.com/caddyserver/caddy) | سيرفر ويب بـHTTPS تلقائي | HTTPS تلقائي بدون إعداد | أمام أي خدمة |
| [cloudflared](https://github.com/cloudflare/cloudflared) | نفق Cloudflare | نفق للوصول لخدمتك بدون IP عام | مع أي خدمة محلية |
| [dependabot-core](https://github.com/dependabot/dependabot-core) | تحديث التبعيات من GitHub | تحديث تبعيات مدمج في GitHub | مع actions |
| [compose](https://github.com/docker/compose) | تشغيل عدة حاويات محليًا | تشغيل عدة خدمات محليًا بأمر واحد | مع كل حاجة self-hosted |
| [flux2](https://github.com/fluxcd/flux2) | GitOps مستمر | GitOps مستمر | بديل أو مكمّل لargo-cd |
| [sentry](https://github.com/getsentry/sentry) | تتبّع الأخطاء | تتبّع أخطاء الواجهة والباكند | مع أي تطبيق |
| [gitleaks](https://github.com/gitleaks/gitleaks) | فحص الأسرار في git | فحص أسرار في git | بوابة pre-commit أو CI |
| [grafana](https://github.com/grafana/grafana) | لوحات مراقبة | لوحات مراقبة على كل المصادر | مع prometheus وloki |
| [loki](https://github.com/grafana/loki) | تجميع السجلات | تجميع سجلات خفيف | مع grafana |
| [terraform](https://github.com/hashicorp/terraform) | بنية تحتية بالكود | بنية تحتية بالكود لكل المزوّدين | مع أي cloud |
| [vault](https://github.com/hashicorp/vault) | خزنة أسرار | خزنة أسرار بسياسات | مع k8s وCI |
| [helm](https://github.com/helm/helm) | إدارة نشر Kubernetes | قوالب نشر Kubernetes | مع argocd أو flux |
| [infisical](https://github.com/Infisical/infisical) |  |  |  |
| [jaeger](https://github.com/jaegertracing/jaeger) | تتبّع موزّع | تتبّع موزّع للطلبات | مع opentelemetry |
| [k3s](https://github.com/k3s-io/k3s) | Kubernetes خفيف | Kubernetes خفيف لجهاز واحد | مع helm |
| [kubernetes](https://github.com/kubernetes/kubernetes) | تنسيق الحاويات | تنسيق حاويات وتوسّع | مع helm وargo-cd |
| [uptime-kuma](https://github.com/louislam/uptime-kuma) | مراقبة توفر الخدمات | مراقبة توفر المواقع والخدمات | مع تنبيهات |
| [moby](https://github.com/moby/moby) | محرك دوكر الأساسي | محرك الحاويات الأساسي | أساس docker/compose |
| [act](https://github.com/nektos/act) | تشغيل GitHub Actions محليًا | تشغيل الـworkflow محليًا قبل الرفع | مع docker |
| [netdata](https://github.com/netdata/netdata) | مراقبة فورية للخادم | مراقبة فورية بلا إعداد | على أي خادم |
| [nginx](https://github.com/nginx/nginx) | سيرفر ويب وبروكسي | سيرفر ويب وبروكسي | أمام أي خدمة |
| [opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | جمع تتبّع ومقاييس وسجلات | موحّد تتبّع ومقاييس وسجلات | يرسل لjaeger أو prometheus |
| [opentofu](https://github.com/opentofu/opentofu) | بديل مفتوح لـTerraform | بديل مفتوح لـterraform | نفس ملفات HCL |
| [podman](https://github.com/podman-container-tools/podman) |  |  |  |
| [pre-commit](https://github.com/pre-commit/pre-commit) | بوابات قبل الكوميت | بوابات تلقائية قبل الكوميت | مع ktlint وdetekt وgitleaks |
| [prometheus](https://github.com/prometheus/prometheus) | جمع مقاييس وتنبيهات | مقاييس وتنبيهات | مع grafana |
| [pulumi](https://github.com/pulumi/pulumi) | بنية تحتية بكود لغات عادية | بنية تحتية بلغات برمجة عادية | مع k8s أو cloud |
| [renovate](https://github.com/renovatebot/renovate) | تحديث التبعيات تلقائيًا | تحديث تبعيات آلي بـPR | مع CI |
| [restic](https://github.com/restic/restic) | نسخ احتياطي مشفّر | نسخ احتياطي مشفّر | مع أي تخزين |
| [semantic-release](https://github.com/semantic-release/semantic-release) | إصدارات وسجل تغييرات آلي | إصدارات وسجل تغييرات آلي | مع CI |
| [cosign](https://github.com/sigstore/cosign) | توقيع الصور والتحقق منها | توقيع الصور والتحقق منها | مع CI وregistry |
| [traefik](https://github.com/traefik/traefik) | بوابة عكسية تكتشف الخدمات | بوابة عكسية تكتشف الخدمات | مع docker أو k8s |
| [trufflehog](https://github.com/trufflesecurity/trufflehog) | كشف أسرار مسرّبة | كشف أسرار مسرّبة في تاريخ git | في CI قبل الدمج |

**التحقق والجاهزية**

| الأداة | جاهزة إزاي (من ملفات البناء) | محتاجة إيه (بالاقتباس) | جارح: تستخدم؟ · فين | الرخصة · ملفها | آخر كوميت | ★ |
|---|---|---|---|---|---|---|
| runner | [غير متحقق] | تشغيل ذاتي (self-host): «nments](https://github.com/actions/virtual-environments), or…» | yes · publish | `MIT` · `LICENSE` | 2026-12-16 | 6465 |
| ansible | pip · pip | مفيش إشارة في README | yes · publish | `GPL-3.0` · `COPYING` | 2026-12-17 | 71790 |
| trivy | docker · go | مفيش إشارة في README | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-17 | 40770 |
| argo-cd | docker · go · بناء من المصدر (make) | مفيش إشارة في README | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-17 | 24836 |
| server | [غير متحقق] | تشغيل ذاتي (self-host): «und in our help center at: https://help.bitwarden.com/articl…» · بيذكر خطة مدفوعة: «le=flat-square&logo=docker&logoColor=white&label=&color=2496…» | yes · backend / publish | غير مصنّفة آليًا · `LICENSE.txt` | 2026-12-17 | 20854 |
| caddy | go | مفيش إشارة في README | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-02 | 80201 |
| cloudflared | docker · go · بناء من المصدر (make) | حساب/تسجيل: «udflare Tunnel, you'll need to complete a few steps in the C…» | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-17 | 17035 |
| dependabot-core | ruby | مفتاح API: «script's source code](bin/dry-run.rb). For example: 1. `LOCA…» · تشغيل ذاتي (self-host): «tion here at GitHub, and advanced users can also leverage it…» | yes · publish | `MIT` · `LICENSE` | 2026-12-17 | 5909 |
| compose | docker · go · بناء من المصدر (make) | مفيش إشارة في README | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-16 | 39306 |
| flux2 | docker · go · بناء من المصدر (make) | مفيش إشارة في README | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-10 | 8810 |
| sentry | بناء من المصدر (make) · npm · pip | مفيش إشارة في README | yes · backend / publish | غير مصنّفة آليًا · `LICENSE.md` | 2026-12-17 | 46007 |
| gitleaks | docker · go · بناء من المصدر (make) | مفتاح API: «icense] Gitleaks is a tool for **detecting** secrets like pa…» | yes · publish | `MIT` · `LICENSE` | 2026-10-23 | 31907 |
| grafana | docker · go · بناء من المصدر (make) · npm | حساب/تسجيل: «r metrics no matter where they are stored. Create, explore, …» | yes · backend / publish | `AGPL-3.0` · `LICENSE` | 2026-12-17 | 78591 |
| loki | go · بناء من المصدر (make) | مفيش إشارة في README | yes · backend / publish | `AGPL-3.0` · `LICENSE` | 2026-12-17 | 29614 |
| terraform | docker · go · بناء من المصدر (make) | مفيش إشارة في README | yes · publish | غير مصنّفة آليًا · `LICENSE` | 2026-12-08 | 50507 |
| vault | docker · go · بناء من المصدر (make) | مفتاح API: «ecret is anything that you want to tightly control access to…» | yes · backend / publish | غير مصنّفة آليًا · `LICENSE` | 2026-12-04 | 36646 |
| helm | go · بناء من المصدر (make) | مفيش إشارة في README | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-17 | 30792 |
| infisical | بناء من المصدر (make) · npm | حساب/تسجيل: «ical_github_repo4.png" width="100%" alt="Infisical secrets m…» · تشغيل ذاتي (self-host): «cal.com/">Infisical Cloud</a> | <a href="https://infisical.c…» | yes · backend / publish | غير مصنّفة آليًا · `LICENSE` | 2026-12-17 | 34241 |
| jaeger | go · بناء من المصدر (make) | مفيش إشارة في README | yes · backend / publish | `Apache-2.0` · `LICENSE` | 2026-12-17 | 23533 |
| k3s | docker · docker compose · go · بناء من المصدر (make) | مفيش إشارة في README | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-17 | 34737 |
| kubernetes | go · بناء من المصدر (make) | مفيش إشارة في README | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-17 | 127771 |
| uptime-kuma | npm | حساب/تسجيل: «6205815-ad62-488c-83ec-a5b0d0689f7c.jpg" width="700" alt="Up…» · تشغيل ذاتي (self-host): «me Kuma Logo" /> </div> # Uptime Kuma Uptime Kuma is an easy…» | yes · backend / publish | `MIT` · `LICENSE` | 2026-12-14 | 95671 |
| moby | docker · go · بناء من المصدر (make) | مفيش إشارة في README | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-16 | 72393 |
| act | go · بناء من المصدر (make) | مفيش إشارة في README | yes · publish | `MIT` · `LICENSE` | 2026-11-27 | 72957 |
| netdata | بناء من المصدر (CMake) · docker | GPU: «kernel features and hardware sensors for errors, including I…» · حساب/تسجيل: «ime** – Every piece of data gets its meaning when it is coll…» · تشغيل ذاتي (self-host): «erience and uptime views<br>• RBAC, SSO, SCIM<br>• SaaS or E…» · بيذكر خطة مدفوعة: «guration for alerts and data collection * Role-based access …» | yes · backend / publish | `GPL-3.0` · `LICENSE` | 2026-12-17 | 81943 |
| nginx | [غير متحقق] | مفيش إشارة في README | yes · publish | `BSD-2-Clause` · `LICENSE` | 2026-12-17 | 34517 |
| opentelemetry-collector | go · بناء من المصدر (make) | حساب/تسجيل: «via video calls. If you are new to the CNCF Slack community,…» | yes · backend / publish | `Apache-2.0` · `LICENSE` | 2026-12-17 | 7884 |
| opentofu | go · بناء من المصدر (make) | مفيش إشارة في README | yes · publish | `MPL-2.0` · `.licensei.toml` | 2026-12-17 | 31260 |
| podman | go · بناء من المصدر (make) · pip | مفيش إشارة في README | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-17 | 33540 |
| pre-commit | pip | مفيش إشارة في README | yes · publish | `MIT` · `LICENSE` | 2026-12-11 | 15738 |
| prometheus | docker · go · بناء من المصدر (make) | حساب/تسجيل: «very** or **static configuration** * Multiple modes of **gra…» | yes · backend / publish | `Apache-2.0` · `LICENSE` | 2026-12-17 | 68416 |
| pulumi | بناء من المصدر (make) | بيذكر خطة مدفوعة: «{ attributes: [{ name: "id", type: "S" }], hashKey: "id", bi…» | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-17 | 26014 |
| renovate | npm · pip | تشغيل ذاتي (self-host): «responds with priority to user activity. Mend offers cloud-h…» · بيذكر خطة مدفوعة: «ee) - [Mend Renovate Enterprise](https://www.mend.io/mend-re…» | yes · publish | `AGPL-3.0` · `license` | 2026-12-17 | 23546 |
| restic | go · بناء من المصدر (make) | مفيش إشارة في README | yes · publish | `BSD-2-Clause` · `LICENSE` | 2026-12-08 | 37940 |
| semantic-release | npm | مفيش إشارة في README | yes · publish | `MIT` · `LICENSE` | 2026-12-14 | 24237 |
| cosign | docker · go · بناء من المصدر (make) | حساب/تسجيل: «for more information. ### Blobs You can publish an artifact …» | yes · publish | `Apache-2.0` · `LICENSE` | 2026-12-17 | 6536 |
| traefik | docker · go · بناء من المصدر (make) | حساب/تسجيل: «ontend of Traefik. ![Web UI Providers](docs/content/assets/i…» | yes · publish | `MIT` · `LICENSE.md` | 2026-12-17 | 66002 |
| trufflehog | docker · go · بناء من المصدر (make) | مفتاح API: «machine uses to authenticate itself to another machine. This…» | yes · publish | `AGPL-3.0` · `LICENSE` | 2026-12-16 | 30167 |

## لجارح: نبدأ بإيه

**١٢٣ أداة `yes`** (تشتغل عندنا فعلًا) · **٤ `needs_device`** (محتاجة تليفون) · **٠ `no`** (فيها مانع مقيس).

**الترتيب بأمر المالك: الذاكرة والتقييم والأدوات الأول، وأندرويد بعدهم.**

### memory — الذاكرة (بتتبني دلوقتي) — ٩ أداة

| الأداة | بتفتح إيه | تتركب إزاي | جاهزة إزاي |
|---|---|---|---|
| [chroma](https://github.com/chroma-core/chroma) | قاعدة متجهات محلية بسطر واحد | تحت langchain أو llama_index | cargo · docker · docker compose · pip · pip |
| [haystack](https://github.com/deepset-ai/haystack) | خطوط بحث وRAG جاهزة للإنتاج | مع qdrant مخزن، وfastapi للنشر | pip |
| [letta](https://github.com/letta-ai/letta) | وكيل بذاكرة طويلة وإدارة سياق | مع postgres للتخزين، وlitellm للموديل | [غير متحقق] |
| [mem0](https://github.com/mem0ai/mem0) | ذاكرة دائمة للوكيل بين الجلسات | مع qdrant أو chroma كمخزن | بناء من المصدر (make) · pip |
| [milvus](https://github.com/milvus-io/milvus) | متجهات بمليارات الصفوف | docker أو helm، ومع أي إطار RAG | docker compose · go · بناء من المصدر (make) |
| [pgvector](https://github.com/pgvector/pgvector) | بحث متجهات جوّه نفس قاعدة البيانات | مع postgres وsqlalchemy — من غير خدمة زيادة | docker · بناء من المصدر (make) |
| [qdrant](https://github.com/qdrant/qdrant) | بحث متجهات سريع بمستوى إنتاج | مع fastapi كخدمة، وأي إطار RAG | cargo · docker |
| [llama_index](https://github.com/run-llama/llama_index) | RAG: فهرسة مستنداتك وسؤالها بمصادر | مع chroma أو qdrant كمخزن متجهات | بناء من المصدر (make) · pip |
| [weaviate](https://github.com/weaviate/weaviate) | بحث هجين (نص + متجه) بمخطط | مع llama_index، وdocker للتشغيل | docker · docker compose · go · بناء من المصدر (make) · pip |

### eval — التقييم (بوابته جديدة) — ١١ أداة

| الأداة | بتفتح إيه | تتركب إزاي | جاهزة إزاي |
|---|---|---|---|
| [phoenix](https://github.com/Arize-ai/phoenix) | مراقبة وتجارب وتقييم بصري | مع openllmetry للتتبّع | docker · docker compose · بناء من المصدر (make) · pip |
| [opik](https://github.com/comet-ml/opik) | تتبّع وتجارب وتقييم للـLLM | مع أي إطار LLM | بناء من المصدر (make) |
| [deepeval](https://github.com/confident-ai/deepeval) | اختبارات تقييم في CI ببوابة نجاح/فشل | مع pytest وactions/runner | pip |
| [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | أرقام قياسية لمقارنة الموديلات | مع vllm أو ollama محليًا | pip |
| [guardrails](https://github.com/guardrails-ai/guardrails) | قواعد تحقق على مخرجات الموديل | حول أي وكيل قبل ما الرد يطلع | بناء من المصدر (make) · pip |
| [langfuse](https://github.com/langfuse/langfuse) | تتبّع كل نداء وتكلفته + إدارة برومتات | يتركب على أي إطار بـSDK أو OTEL | docker compose · npm |
| [Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) |  |  | cargo · docker · بناء من المصدر (make) · npm · pip |
| [promptfoo](https://github.com/promptfoo/promptfoo) | اختبار برومتات ومقارنة موديلات بفيكتورات | في CI على actions/runner | docker · npm |
| [dspy](https://github.com/stanfordnlp/dspy) | تحسين البرومت والخط تلقائيًا من أمثلة | مع أي موديل، والقياس على lm-evaluation-harness | pip |
| [openllmetry](https://github.com/traceloop/openllmetry) | تتبّع OpenTelemetry لأي تطبيق LLM | مع jaeger أو grafana للعرض | npm |
| [ragas](https://github.com/vibrantlabsai/ragas) |  |  | بناء من المصدر (make) · pip |

### tools — الأدوات وMCP — ١٦ أداة

| الأداة | بتفتح إيه | تتركب إزاي | جاهزة إزاي |
|---|---|---|---|
| [instructor](https://github.com/567-labs/instructor) | مخرجات JSON منظمة بمخطط Pydantic | مع أي موديل، وجوه fastapi | pip · pip |
| [agno](https://github.com/agno-agi/agno) | وكيل خفيف بأدوات وذاكرة وتخزين | مع أي مزوّد، والواجهة على streamlit أو gradio | [غير متحقق] |
| [litellm](https://github.com/BerriAI/litellm) | واجهة موحّدة لكل المزوّدين + تحكم تكلفة | تحت أي إطار: langchain أو crewai أو agno | بناء من المصدر (make) · pip |
| [crewAI](https://github.com/crewAIInc/crewAI) | فريق وكلاء بأدوار على مهمة واحدة | فوق litellm للموديلات، وتقييمه بـragas أو deepeval | pip |
| [haystack](https://github.com/deepset-ai/haystack) | خطوط بحث وRAG جاهزة للإنتاج | مع qdrant مخزن، وfastapi للنشر | pip |
| [adk-python](https://github.com/google/adk-python) | إطار وكلاء جوجل بأدوات وجلسات | مع Gemini، وfastapi للنشر | pip |
| [guardrails](https://github.com/guardrails-ai/guardrails) | قواعد تحقق على مخرجات الموديل | حول أي وكيل قبل ما الرد يطلع | بناء من المصدر (make) · pip |
| [smolagents](https://github.com/huggingface/smolagents) | وكلاء بكتابة كود بأقل سطور | مع أي موديل، وساندبوكس للتنفيذ | docker · بناء من المصدر (make) · pip |
| [langchain](https://github.com/langchain-ai/langchain) | خط أنابيب كامل: موديل + أدوات + ذاكرة في كود واحد | يتركب على أي مزوّد عبر litellm، والذاكرة على pgvector أو chroma | [غير متحقق] |
| [langgraph](https://github.com/langchain-ai/langgraph) | وكلاء بحالة: فروع وحلقات واستئناف بعد الفشل | فوق langchain، والتتبّع على langfuse | بناء من المصدر (make) |
| [semantic-kernel](https://github.com/microsoft/semantic-kernel) | دمج موديلات وأدوات في C# وPython | مع pgvector للذاكرة، وأي مزوّد عبر litellm | [غير متحقق] |
| [modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol) | مواصفة ربط الوكيل بالأدوات (MCP) | كل عميل وسيرفر MCP بيتبعها | npm |
| [Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) |  |  | cargo · docker · بناء من المصدر (make) · npm · pip |
| [openai-agents-python](https://github.com/openai/openai-agents-python) | وكلاء بـhandoffs وأدوات بسيطة | محتاج مفتاح مزوّد، والتتبّع على langfuse | بناء من المصدر (make) · pip |
| [pydantic-ai](https://github.com/pydantic/pydantic-ai) | وكلاء بمخرجات مضمونة النوع | مع fastapi لتقديم الوكيل كـAPI | بناء من المصدر (make) · pip |
| [llama_index](https://github.com/run-llama/llama_index) | RAG: فهرسة مستنداتك وسؤالها بمصادر | مع chroma أو qdrant كمخزن متجهات | بناء من المصدر (make) · pip |

### backend — ٤٣ أداة

| الأداة | بتفتح إيه | تتركب إزاي | جاهزة إزاي |
|---|---|---|---|
| [litellm](https://github.com/BerriAI/litellm) | واجهة موحّدة لكل المزوّدين + تحكم تكلفة | تحت أي إطار: langchain أو crewai أو agno | بناء من المصدر (make) · pip |
| [kafka](https://github.com/apache/kafka) | بث أحداث وطوابير كبيرة | مع k8s والمراقبة | gradle |
| [celery](https://github.com/celery/celery) | مهام خلفية موزّعة ببايثون | مع redis أو rabbitmq | بناء من المصدر (make) · pip · pip |
| [drizzle-orm](https://github.com/drizzle-team/drizzle-orm) | ORM بـTypeScript بأنواع كاملة | مع postgres وnest أو hono | npm |
| [express](https://github.com/expressjs/express) | HTTP خفيف وسريع لـNode | مع أي قاعدة وmiddleware | npm |
| [fastapi](https://github.com/fastapi/fastapi) | API ببايثون + توثيق OpenAPI تلقائي | مع uvicorn وpydantic | pip |
| [gin](https://github.com/gin-gonic/gin) | HTTP عالي الأداء في Go | مع postgres | go · بناء من المصدر (make) |
| [fiber](https://github.com/gofiber/fiber) | HTTP سريع في Go بواجهة زي express | مع أي قاعدة | go · بناء من المصدر (make) |
| [grpc](https://github.com/grpc/grpc) | RPC سريع بين الخدمات | مع protobuf وأي لغة | بناء من المصدر (CMake) · composer · بناء من المصدر (make) · pip · pip · ruby |
| [graphql-engine](https://github.com/hasura/graphql-engine) | GraphQL تلقائي فوق قاعدة البيانات | مع postgres | بناء من المصدر (make) |
| [hono](https://github.com/honojs/hono) | HTTP سريع يشتغل على أي runtime | مع node أو Cloudflare Workers | npm |
| [keycloak](https://github.com/keycloak/keycloak) | مصادقة وSSO وOIDC جاهز | أمام أي API | maven |
| [uvicorn](https://github.com/Kludex/uvicorn) |  |  | pip |
| [litestar](https://github.com/litestar-org/litestar) | إطار API ببايثون عالي الأداء | مع pydantic | بناء من المصدر (make) · pip |
| [meilisearch](https://github.com/meilisearch/meilisearch) | بحث فوري بجودة عالية | مع fastapi كخدمة بحث | cargo · docker |
| [nats-server](https://github.com/nats-io/nats-server) | ناقل رسائل pub/sub خفيف | مع taskiq وأي خدمة | go |
| [nest](https://github.com/nestjs/nest) | باكند Node منظم بالوحدات والحقن | مع prisma أو drizzle | npm |
| [kratos](https://github.com/ory/kratos) | هوية ومصادقة قابلة للتخصيص | مع أي API عبر OIDC | go · بناء من المصدر (make) · npm |
| [postgres](https://github.com/postgres/postgres) | قاعدة علائقية موثوقة | مع pgvector للبحث المتجهي | بناء من المصدر (make) |
| [orm](https://github.com/prisma/orm) |  |  | npm |
| [pydantic](https://github.com/pydantic/pydantic) | تحقق وتحويل بيانات بالأنواع | أساس fastapi وinstructor | بناء من المصدر (make) · pip |
| [quarkus](https://github.com/quarkusio/quarkus) | جافا سريع البدء للـcontainers | مع k8s | maven |
| [rabbitmq-server](https://github.com/rabbitmq/rabbitmq-server) | طوابير رسائل بضمانات تسليم | مع celery | بناء من المصدر (make) |
| [redis](https://github.com/redis/redis) | كاش وطوابير ومعدلات | مع celery أو taskiq | بناء من المصدر (make) |
| [spring-boot](https://github.com/spring-projects/spring-boot) | باكند جافا متكامل للإنتاج | مع postgres وkafka | gradle |
| [sqlalchemy](https://github.com/sqlalchemy/sqlalchemy) | ORM ومخططات قاعدة بيانات | مع postgres أو pgvector | pip · pip |
| [supabase](https://github.com/supabase/supabase) | Postgres + مصادقة + تخزين + API جاهز | باكند كامل بسرعة | بناء من المصدر (make) · npm |
| [supertokens-core](https://github.com/supertokens/supertokens-core) | جلسات ومصادقة self-host جاهزة | مع express أو fastapi | gradle |
| [taskiq](https://github.com/taskiq-python/taskiq) | مهام غير متزامنة حديثة ببايثون | مع redis أو nats | npm · pip |
| [temporal](https://github.com/temporalio/temporal) | سير عمل طويل الأمد بمقاومة فشل | مع أي خدمة وقاعدة | go · بناء من المصدر (make) |
| [typesense](https://github.com/typesense/typesense) | بحث وتوصيات سريع | بديل meilisearch | بناء من المصدر (CMake) |
| [valkey](https://github.com/valkey-io/valkey) | بديل مفتوح لريديس بنفس البروتوكول | مكان redis من غير تغيير كود | بناء من المصدر (CMake) · بناء من المصدر (make) |
| [server](https://github.com/bitwarden/server) | مدير كلمات سر self-hosted | للفريق | [غير متحقق] |
| [sentry](https://github.com/getsentry/sentry) | تتبّع أخطاء الواجهة والباكند | مع أي تطبيق | بناء من المصدر (make) · npm · pip |
| [grafana](https://github.com/grafana/grafana) | لوحات مراقبة على كل المصادر | مع prometheus وloki | docker · go · بناء من المصدر (make) · npm |
| [loki](https://github.com/grafana/loki) | تجميع سجلات خفيف | مع grafana | go · بناء من المصدر (make) |
| [vault](https://github.com/hashicorp/vault) | خزنة أسرار بسياسات | مع k8s وCI | docker · go · بناء من المصدر (make) |
| [infisical](https://github.com/Infisical/infisical) |  |  | بناء من المصدر (make) · npm |
| [jaeger](https://github.com/jaegertracing/jaeger) | تتبّع موزّع للطلبات | مع opentelemetry | go · بناء من المصدر (make) |
| [uptime-kuma](https://github.com/louislam/uptime-kuma) | مراقبة توفر المواقع والخدمات | مع تنبيهات | npm |
| [netdata](https://github.com/netdata/netdata) | مراقبة فورية بلا إعداد | على أي خادم | بناء من المصدر (CMake) · docker |
| [opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | موحّد تتبّع ومقاييس وسجلات | يرسل لjaeger أو prometheus | go · بناء من المصدر (make) |
| [prometheus](https://github.com/prometheus/prometheus) | مقاييس وتنبيهات | مع grafana | docker · go · بناء من المصدر (make) |

### android-app — ٢٢ أداة

| الأداة | بتفتح إيه | تتركب إزاي | جاهزة إزاي |
|---|---|---|---|
| [androidx](https://github.com/androidx/androidx) | مكتبات أندرويد الرسمية: Compose وLifecycle وRoom | أساس أي تطبيق، مع gradle | gradle |
| [media](https://github.com/androidx/media) | تشغيل صوت وفيديو جوه التطبيق | مع Compose | gradle |
| [appium](https://github.com/appium/appium) | أتمتة اختبار التطبيق على أجهزة حقيقية | مع محاكي أندرويد في CI | npm |
| [coil](https://github.com/coil-kt/coil) | تحميل صور غير متزامن لـCompose | مع okhttp للكاش | gradle |
| [detekt](https://github.com/detekt/detekt) | قواعد جودة لكوتلن | في CI مع gradle | gradle |
| [fastlane](https://github.com/fastlane/fastlane) | بناء وتوقيع ونشر آلي | مع gradle وCI | ruby |
| [android-emulator-container-scripts](https://github.com/google/android-emulator-container-scripts) | محاكي أندرويد في Docker للـCI | مع appium وgradle | pip |
| [dagger](https://github.com/google/dagger) | حقن تبعيات مُتحقَّق وقت البناء | مع gradle وksp | [غير متحقق] |
| [ksp](https://github.com/google/ksp) | توليد كود وقت البناء بدل kapt | مع Room وMoshi وDagger | gradle |
| [gradle](https://github.com/gradle/gradle) | نظام البناء والاعتماديات | أساس كل مشروع أندرويد | gradle |
| [koin](https://github.com/InsertKoinIO/koin) | حقن تبعيات بسيط وقت التشغيل | مع Compose وViewModel | [غير متحقق] |
| [kotlin](https://github.com/JetBrains/kotlin) |  |  | gradle |
| [junit-framework](https://github.com/junit-team/junit-framework) |  |  | gradle |
| [kotlinx.coroutines](https://github.com/Kotlin/kotlinx.coroutines) | تزامن غير متزامن بدون callbacks | مع أي مكتبة شبكة أو قاعدة بيانات | gradle |
| [ktlint](https://github.com/ktlint/ktlint) |  |  | gradle |
| [okhttp](https://github.com/lysine-dev/okhttp) |  |  | gradle |
| [retrofit](https://github.com/lysine-dev/retrofit) |  |  | gradle |
| [mockito](https://github.com/mockito/mockito) | mocking لجافا وأندرويد | مع junit5 | gradle |
| [mockk](https://github.com/mockk/mockk) | mocking بكوتلن في الاختبارات | مع junit5 | gradle |
| [robolectric](https://github.com/robolectric/robolectric) | اختبارات أندرويد على الـJVM بسرعة | مع junit5 | gradle |
| [leakcanary](https://github.com/square/leakcanary) | كشف تسريب الذاكرة أثناء التطوير | مع debug build | gradle |
| [moshi](https://github.com/square/moshi) | JSON لموديلات كوتلن | مع retrofit وksp | gradle |

### publish — ٣٨ أداة

| الأداة | بتفتح إيه | تتركب إزاي | جاهزة إزاي |
|---|---|---|---|
| [runner](https://github.com/actions/runner) | تشغيل الـjobs على أجهزة تخصك | مع أي workflow | [غير متحقق] |
| [ansible](https://github.com/ansible/ansible) | إعداد خوادم بدون وكيل | مع أي VPS | pip · pip |
| [trivy](https://github.com/aquasecurity/trivy) | فحص ثغرات الصور والملفات | في CI | docker · go |
| [argo-cd](https://github.com/argoproj/argo-cd) | نشر GitOps من المستودع | مع k8s وhelm | docker · go · بناء من المصدر (make) |
| [server](https://github.com/bitwarden/server) | مدير كلمات سر self-hosted | للفريق | [غير متحقق] |
| [caddy](https://github.com/caddyserver/caddy) | HTTPS تلقائي بدون إعداد | أمام أي خدمة | go |
| [cloudflared](https://github.com/cloudflare/cloudflared) | نفق للوصول لخدمتك بدون IP عام | مع أي خدمة محلية | docker · go · بناء من المصدر (make) |
| [dependabot-core](https://github.com/dependabot/dependabot-core) | تحديث تبعيات مدمج في GitHub | مع actions | ruby |
| [compose](https://github.com/docker/compose) | تشغيل عدة خدمات محليًا بأمر واحد | مع كل حاجة self-hosted | docker · go · بناء من المصدر (make) |
| [flux2](https://github.com/fluxcd/flux2) | GitOps مستمر | بديل أو مكمّل لargo-cd | docker · go · بناء من المصدر (make) |
| [sentry](https://github.com/getsentry/sentry) | تتبّع أخطاء الواجهة والباكند | مع أي تطبيق | بناء من المصدر (make) · npm · pip |
| [gitleaks](https://github.com/gitleaks/gitleaks) | فحص أسرار في git | بوابة pre-commit أو CI | docker · go · بناء من المصدر (make) |
| [grafana](https://github.com/grafana/grafana) | لوحات مراقبة على كل المصادر | مع prometheus وloki | docker · go · بناء من المصدر (make) · npm |
| [loki](https://github.com/grafana/loki) | تجميع سجلات خفيف | مع grafana | go · بناء من المصدر (make) |
| [terraform](https://github.com/hashicorp/terraform) | بنية تحتية بالكود لكل المزوّدين | مع أي cloud | docker · go · بناء من المصدر (make) |
| [vault](https://github.com/hashicorp/vault) | خزنة أسرار بسياسات | مع k8s وCI | docker · go · بناء من المصدر (make) |
| [helm](https://github.com/helm/helm) | قوالب نشر Kubernetes | مع argocd أو flux | go · بناء من المصدر (make) |
| [infisical](https://github.com/Infisical/infisical) |  |  | بناء من المصدر (make) · npm |
| [jaeger](https://github.com/jaegertracing/jaeger) | تتبّع موزّع للطلبات | مع opentelemetry | go · بناء من المصدر (make) |
| [k3s](https://github.com/k3s-io/k3s) | Kubernetes خفيف لجهاز واحد | مع helm | docker · docker compose · go · بناء من المصدر (make) |
| [kubernetes](https://github.com/kubernetes/kubernetes) | تنسيق حاويات وتوسّع | مع helm وargo-cd | go · بناء من المصدر (make) |
| [uptime-kuma](https://github.com/louislam/uptime-kuma) | مراقبة توفر المواقع والخدمات | مع تنبيهات | npm |
| [moby](https://github.com/moby/moby) | محرك الحاويات الأساسي | أساس docker/compose | docker · go · بناء من المصدر (make) |
| [act](https://github.com/nektos/act) | تشغيل الـworkflow محليًا قبل الرفع | مع docker | go · بناء من المصدر (make) |
| [netdata](https://github.com/netdata/netdata) | مراقبة فورية بلا إعداد | على أي خادم | بناء من المصدر (CMake) · docker |
| [nginx](https://github.com/nginx/nginx) | سيرفر ويب وبروكسي | أمام أي خدمة | [غير متحقق] |
| [opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | موحّد تتبّع ومقاييس وسجلات | يرسل لjaeger أو prometheus | go · بناء من المصدر (make) |
| [opentofu](https://github.com/opentofu/opentofu) | بديل مفتوح لـterraform | نفس ملفات HCL | go · بناء من المصدر (make) |
| [podman](https://github.com/podman-container-tools/podman) |  |  | go · بناء من المصدر (make) · pip |
| [pre-commit](https://github.com/pre-commit/pre-commit) | بوابات تلقائية قبل الكوميت | مع ktlint وdetekt وgitleaks | pip |
| [prometheus](https://github.com/prometheus/prometheus) | مقاييس وتنبيهات | مع grafana | docker · go · بناء من المصدر (make) |
| [pulumi](https://github.com/pulumi/pulumi) | بنية تحتية بلغات برمجة عادية | مع k8s أو cloud | بناء من المصدر (make) |
| [renovate](https://github.com/renovatebot/renovate) | تحديث تبعيات آلي بـPR | مع CI | npm · pip |
| [restic](https://github.com/restic/restic) | نسخ احتياطي مشفّر | مع أي تخزين | go · بناء من المصدر (make) |
| [semantic-release](https://github.com/semantic-release/semantic-release) | إصدارات وسجل تغييرات آلي | مع CI | npm |
| [cosign](https://github.com/sigstore/cosign) | توقيع الصور والتحقق منها | مع CI وregistry | docker · go · بناء من المصدر (make) |
| [traefik](https://github.com/traefik/traefik) | بوابة عكسية تكتشف الخدمات | مع docker أو k8s | docker · go · بناء من المصدر (make) |
| [trufflehog](https://github.com/trufflesecurity/trufflehog) | كشف أسرار مسرّبة في تاريخ git | في CI قبل الدمج | docker · go · بناء من المصدر (make) |

### needs_device — محتاجة تليفون

| الأداة | السبب |
|---|---|
| [AAswordman/Operit](https://github.com/AAswordman/Operit) | أداة بتشتغل على جهاز أندرويد نفسه (IDE/وكيل على الموبايل) — محتاجة تليفون |
| [salmanashraf/mobile-ai-agents](https://github.com/salmanashraf/mobile-ai-agents) | أداة بتشتغل على جهاز أندرويد نفسه (IDE/وكيل على الموبايل) — محتاجة تليفون |
| [sunmughan/Conzyx](https://github.com/sunmughan/Conzyx) | أداة بتشتغل على جهاز أندرويد نفسه (IDE/وكيل على الموبايل) — محتاجة تليفون |
| [znzsofficial/NeLuaJ](https://github.com/znzsofficial/NeLuaJ) | أداة بتشتغل على جهاز أندرويد نفسه (IDE/وكيل على الموبايل) — محتاجة تليفون |

## حقول غير متحققة (باسمها)

الحقول اللي مقدرتش أثبتها من المصدر. مكتوبة بدل ما نخمّنها:

| الأداة | الحقل | السبب |
|---|---|---|
| agno-agi/agno | `ready` | مفيش ملف بناء في الجذر — البنية أعمق من مستوى واحد |
| Arize-ai/phoenix | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| BerriAI/litellm | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| langchain-ai/langchain | `ready` | مفيش ملف بناء في الجذر — البنية أعمق من مستوى واحد |
| langfuse/langfuse | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| letta-ai/letta | `ready` | مفيش ملف بناء في الجذر — البنية أعمق من مستوى واحد |
| microsoft/semantic-kernel | `ready` | مفيش ملف بناء في الجذر — البنية أعمق من مستوى واحد |
| modelcontextprotocol/modelcontextprotocol | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| NVIDIA-NeMo/Guardrails | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| pgvector/pgvector | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| weaviate/weaviate | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| google/dagger | `ready` | مفيش ملف بناء في الجذر — البنية أعمق من مستوى واحد |
| InsertKoinIO/koin | `ready` | مفيش ملف بناء في الجذر — البنية أعمق من مستوى واحد |
| JetBrains/kotlin | `license_spdx`, `needs(readme)` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| robolectric/robolectric | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| celery/celery | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| expressjs/express | `needs(readme)` | مفيش README خام في المستودع |
| meilisearch/meilisearch | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| nestjs/nest | `needs(readme)` | مفيش README خام في المستودع |
| postgres/postgres | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| rabbitmq/rabbitmq-server | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| redis/redis | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| spring-projects/spring-boot | `needs(readme)` | مفيش README خام في المستودع |
| supertokens/supertokens-core | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| actions/runner | `ready` | مفيش ملف بناء في الجذر — البنية أعمق من مستوى واحد |
| bitwarden/server | `license_spdx`, `ready` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| getsentry/sentry | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| hashicorp/terraform | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| hashicorp/vault | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| Infisical/infisical | `license_spdx` | GitHub بيرجع NOASSERTION (رخصة مخصصة أو متعددة) |
| nginx/nginx | `ready` | مفيش ملف بناء في الجذر — البنية أعمق من مستوى واحد |

## مرفوض — بالسبب المقيس

عددها **٥**. كلها بسبب **حالة المستودع**، مش بسبب الرخصة.

| المستودع | السبب | الرخصة | آخر كوميت |
|---|---|---|---|
| [google/accompanist](https://github.com/google/accompanist) | آخر كوميت 2025-08-18T20:49:30Z — أقدم من 365 يوم من تاريخ القياس | Apache-2.0 | 2025-08-18 |
| [android/testing-samples](https://github.com/android/testing-samples) | آخر كوميت 2025-07-18T16:15:20Z — أقدم من 365 يوم من تاريخ القياس | Apache-2.0 | 2025-07-18 |
| [google/gradle-recipes](https://github.com/google/gradle-recipes) | تعذّرت قراءته من GitHub API (http 404) | — | — |
| [minio/minio](https://github.com/minio/minio) | المستودع مؤرشف على GitHub (archived=true، قياس 2026-12-17T20:24:52Z) | AGPL-3.0 | 2026-02-12 |
| [redeyes420dev/codex-android-ai-agent](https://github.com/redeyes420dev/codex-android-ai-agent) | آخر كوميت 2025-08-26T07:29:25Z — أقدم من 365 يوم من تاريخ القياس | MIT | 2025-08-26 |

## تحقّق بنفسك

```bash
./verify.sh                 # كل الأدوات
./verify.sh --only Android  # مجلد واحد
```

السكربت بيقيس تاني من GitHub API ويقارن بالبيانات، وبيخرج **بكود فشل** عند أي فرق.
