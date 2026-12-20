<div align="center">

# Rawqi Flow Skills

### مرجع إنتاج الصور والفيديوهات باستخدام Google Flow

**The Google Flow Image & Video Production Reference — professional agent skills, guides, templates, and QA systems.**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/Skills-10-blue.svg)](#the-skills--المهارات)
[![Arabic + English](https://img.shields.io/badge/Docs-Arabic%20%2B%20English-orange.svg)](#العربية)

[English](#english) · [العربية](#العربية) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

</div>

---

## English

**Rawqi Flow Skills** is a free, open-source production reference and collection of practical agent skills for producing better images and videos with Google Flow, Veo, and Nano Banana.

It is built for creators, agencies, and AI agents who need repeatable production quality — not one lucky generation. Each skill turns a brief into an approved plan, a structured prompt pack, a small trial, a quality check, and a clean delivery record.

### The skills

| Skill | Use it for | Main outcome |
|---|---|---|
| [Consistent Talking Character Videos](skills/consistent-talking-character-videos/SKILL.md) | A recurring speaking character with a saved voice | Approved script, locked identity, scene prompts, pronunciation and motion QA, assembly |
| [General Flow Videos](skills/general-flow-videos/SKILL.md) | Explainers, products, ads, stories, image-to-video, multi-shot videos | Storyboard, mode/model choice, prompt pack, credit gates, clip QA |
| [Client Brand Identity](skills/client-brand-identity/SKILL.md) | Capturing a client's logo, colours, fonts, character, voice, rules, and platform sizes | A reusable brand profile every later task must obey |
| [Social Design Posts](skills/social-design-posts/SKILL.md) | Posts, stories, carousels, article images, and branded design sets | Distinct concepts, exact sizes, Arabic-safe text handling, logo/footer QA |
| [Flow Prompt Director](skills/flow-prompt-director/SKILL.md) | Turning an idea into a directed, model-ready prompt | Dramaturgy, mode/model choice, prompt anatomy, repair checks |
| [Flow Storyboard](skills/flow-storyboard/SKILL.md) | Multi-scene stories, ads, explainers, and continuity | Shot list, keyframes, start/end frames, continuity sheet |
| [Nano Banana Image Editing](skills/nano-banana-image-editing/SKILL.md) | Editing people, products, scenes, and branded images | Reference roles, preservation rules, before/after QA |
| [Flow Product Videos](skills/flow-product-videos/SKILL.md) | Product demos, ads, UGC-style clips, and hero shots | Claims-safe storyboard, packshot, CTA, product QA |
| [Arabic Text & Dialect QA](skills/arabic-text-and-dialect-qa/SKILL.md) | Arabic in-image text and spoken dialect dialogue | Word checks, pronunciation risks, verbatim QA score |
| [Batch Production & Assembly](skills/batch-production-and-assembly/SKILL.md) | Batches, queues, budgets, resumes, and final assembly | Manifest, credit ceiling, naming, delivery record |

### How to use

1. Start with **Client Brand Identity** when the work belongs to a client or recurring brand.
2. Choose **Consistent Talking Character Videos** for a saved speaking character, or **General Flow Videos** for everything else on video.
3. Choose **Social Design Posts** for still designs and image sets.
4. Give the skill file to your agent, or copy the skill folder into your agent's skills directory.
5. Approve the script, concept, model, and credit ceiling before generation. Generate a sample first, review it, then run the batch.

### Reference guides

- [Flow modes and models](docs/flow-modes-and-models.md) — choose Text, Frames, Ingredients, Extend, Scene Builder, Characters, or image editing.
- [Prompt cookbook](docs/prompt-cookbook.md) — original examples by production use case.
- [Troubleshooting](docs/troubleshooting.md) — fix identity drift, hands, pronunciation, Arabic text, logos, and credit problems.
- [Execution options](docs/execution-options.md) — manual browser work versus optional CLI/MCP adapters, with safety gates.
- [References](docs/references.md) — open-source projects studied and what this project learned from them.

### Production principles

- **Identity before generation.** Lock the character, voice, logo, colours, and forbidden elements first.
- **Script and concept before credits.** No paid generation from an unapproved brief.
- **Sample before batch.** One scene or a small design sample proves direction before scale.
- **Prompts in detailed English.** Audience-language dialogue and in-image text stay verbatim.
- **Official assets stay official.** Never ask a generator to redraw a logo from a description.
- **QA before delivery.** Check face, hands, props, pronunciation, text, logo, footer, size, and safe zones.
- **No silent downgrades.** If the approved model is unavailable or limited, stop and report how far the work reached.
- **No blind retries.** An uncertain submission may already be billed; reconcile before generating again.

### Repository structure

```text
rawqi-flow-skills/
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md
├── LICENSE
├── docs/
│   ├── flow-modes-and-models.md
│   ├── prompt-cookbook.md
│   ├── troubleshooting.md
│   ├── execution-options.md
│   └── references.md
├── examples/
│   ├── brand-profile.yaml
│   ├── production-manifest.json
│   ├── production-record.md
│   ├── prompt-pack.json
│   ├── qa-scorecard.md
│   └── shot-list.md
├── scripts/
│   └── validate_skills.py
└── skills/
    ├── consistent-talking-character-videos/
    ├── general-flow-videos/
    ├── client-brand-identity/
    ├── social-design-posts/
    ├── flow-prompt-director/
    ├── flow-storyboard/
    ├── nano-banana-image-editing/
    ├── flow-product-videos/
    ├── arabic-text-and-dialect-qa/
    └── batch-production-and-assembly/
```

### Important notes

This is an independent skills project. It is not affiliated with or endorsed by Google. Google Flow, Veo, and Nano Banana are trademarks of their respective owners. Model names, limits, prices, and platform sizes change; verify the live product before a paid run.

These skills contain no client data, accounts, credentials, or private brand assets. Keep private brand profiles and production records outside this public repository.

### Contributing

Ideas, fixes, and improvements are welcome through Issues and Pull Requests. A contribution reaches the main project only after maintainer review and approval. See [CONTRIBUTING.md](CONTRIBUTING.md).

### License

Free to use, copy, modify, and use commercially under the [MIT License](LICENSE). Keep the copyright and license notice.

---

## العربية

<div dir="rtl">

**Rawqi Flow Skills** مرجع إنتاج مجاني ومفتوح المصدر ومجموعة مهارات عملية تساعد الإيجنت وصناع المحتوى والوكالات على إنتاج صور وفيديوهات أفضل باستخدام Google Flow وVeo وNano Banana.

الفكرة مش توليد صورة أو مشهد حلو بالصدفة. الفكرة نظام إنتاج ثابت: فهم الهوية، اعتماد السكريبت أو الفكرة، تجهيز برومبتات منظمة، تجربة عينة صغيرة، فحص الجودة، وبعدين تنفيذ الدفعة وتسليمها بسجل واضح.

### المهارات

| المهارة | تستخدمها في | النتيجة |
|---|---|---|
| [Consistent Talking Character Videos](skills/consistent-talking-character-videos/SKILL.md) | شخصية متكلمة ثابتة بصوت محفوظ | سكريبت معتمد، هوية مقفولة، برومبتات مشاهد، فحص نطق وحركة، وتجميع |
| [General Flow Videos](skills/general-flow-videos/SKILL.md) | شرح، منتج، إعلان، قصة، تحويل صورة لفيديو، مشاهد متعددة | ستوري بورد، اختيار الوضع والنموذج، حزمة برومبتات، حماية كريديت، وفحص كليبات |
| [Client Brand Identity](skills/client-brand-identity/SKILL.md) | لوجو العميل وألوانه وخطوطه وشخصيته وصوته وممنوعاته ومقاسات المنصات | ملف هوية ثابت تلتزم به كل مهمة بعد كده |
| [Social Design Posts](skills/social-design-posts/SKILL.md) | بوستات وستوريات وكاروسيل وصور مقالات ومجموعات تصميم | أفكار مختلفة، مقاسات دقيقة، نص عربي سليم، وفحص اللوجو والفوتر |
| [Flow Prompt Director](skills/flow-prompt-director/SKILL.md) | تحويل الفكرة لبرومبت إخراجي جاهز للنموذج | دراما المشهد، اختيار الوضع والنموذج، بناء البرومبت وإصلاحه |
| [Flow Storyboard](skills/flow-storyboard/SKILL.md) | قصص وإعلانات وشرح متعدد المشاهد | Shot list وفريمات بداية ونهاية واتساق |
| [Nano Banana Image Editing](skills/nano-banana-image-editing/SKILL.md) | تعديل أشخاص ومنتجات ومشاهد وصور براند | أدوار المراجع وقواعد الحفاظ وفحص قبل/بعد |
| [Flow Product Videos](skills/flow-product-videos/SKILL.md) | ديمو منتج وإعلان وUGC ولقطات بطلة | ستوري بورد آمن الادعاءات وPackshot وCTA |
| [Arabic Text & Dialect QA](skills/arabic-text-and-dialect-qa/SKILL.md) | نص عربي داخل الصورة وحوار باللهجة | فحص كلمات ونطق ونص حرفي |
| [Batch Production & Assembly](skills/batch-production-and-assembly/SKILL.md) | دفعات وطوابير وميزانيات واستكمال وتجميع | Manifest وسقف كريديت وتسمية وسجل تسليم |

### طريقة الاستخدام

1. ابدأ بـ **Client Brand Identity** لو الشغل لعميل أو براند متكرر.
2. اختر **Consistent Talking Character Videos** للشخصية المتكلمة المحفوظة، أو **General Flow Videos** لباقي الفيديوهات.
3. اختر **Social Design Posts** للتصميمات والصور.
4. ادي ملف المهارة للإيجنت، أو انسخ فولدر المهارة لمكان Skills عنده.
5. اعتمد السكريبت أو الفكرة والنموذج وسقف الكريديت قبل التوليد، وجرّب عينة الأول.

### أدلة المرجع

- [أوضاع ونماذج Flow](docs/flow-modes-and-models.md)
- [كتاب أمثلة البرومبتات](docs/prompt-cookbook.md)
- [حل المشكلات](docs/troubleshooting.md)
- [خيارات التنفيذ](docs/execution-options.md) — متصفح يدوي أو Adapter اختياري، مع بوابات أمان.
- [المراجع](docs/references.md)

### قواعد الإنتاج

- **الهوية قبل التوليد:** الشخصية والصوت واللوجو والألوان والممنوعات تتقفل الأول.
- **السكريبت والفكرة قبل الكريديت:** مفيش توليد مدفوع من بريف غير معتمد.
- **عينة قبل الدفعة:** مشهد واحد أو عينة تصميم صغيرة تثبت الاتجاه.
- **البرومبت بالإنجليزية المفصلة:** والحوار أو النص العربي يفضل حرفيًا كما هو.
- **الأصول الرسمية تفضل رسمية:** اللوجو ما يترسمش من وصف.
- **فحص قبل التسليم:** وش، إيدين، بروب، نطق، نص، لوجو، فوتر، مقاس، ومناطق أمان.
- **مفيش تخفيض نموذج بصمت:** لو النموذج المعتمد محدود أو غير متاح، نقف ونبلغ وصلنا لفين.
- **مفيش إعادة عمياء:** الطلب غير المؤكد ممكن يكون اتحسب، فلازم نتحقق قبل ما نولد تاني.

### ملاحظات مهمة

ده مشروع Skills مستقل، مش تابع لـGoogle ولا معتمد منها. أسماء النماذج والحدود والأسعار ومقاسات المنصات بتتغير، فلازم تتحقق من المنتج الحي قبل أي تشغيل مدفوع.

المشروع لا يحتوي على بيانات عملاء أو حسابات أو كلمات سر أو أصول براند خاصة. ملفات هوية العملاء الحقيقية وسجلات الإنتاج تفضل خارج الريبو العام.

### المساهمة والترخيص

الأفكار والإصلاحات مرحب بها من خلال Issues وPull Requests، وأي تعديل لا يدخل المشروع الأصلي إلا بعد مراجعة وموافقة صاحب المشروع. راجع [CONTRIBUTING.md](CONTRIBUTING.md).

المشروع مجاني للاستخدام والنسخ والتعديل والاستخدام التجاري تحت [ترخيص MIT](LICENSE)، بشرط الحفاظ على إشعار الحقوق والترخيص.

</div>

---

<div align="center">

**Built by Rawqi — روقي**

[rawqi.com](https://rawqi.com)

</div>
