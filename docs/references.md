# References and Related Projects

## مراجع ومشاريع ذات صلة

This page records public projects reviewed while shaping Rawqi Flow Skills. It is a reading list, not an endorsement, installation guide, or claim that any tool is safe for a particular account.

We write original skills and documentation. Ideas such as dry-run credit quotes, verbatim identity blocks, storyboard gates, and measured clip review are general production practices; text, prompts, code, and assets from other projects must not be copied unless their license clearly allows it and attribution is preserved.

License notes below are cautious summaries from repository metadata at review time. Always check the current license file before reuse. "No license found" means do not copy code or text.

## Flow execution and agent connection

### ffroliva/gflow-cli

- Link: https://github.com/ffroliva/gflow-cli
- What it is: MCP server and CLI for Google Flow video/image generation with character workflows and credit controls.
- What we learned: structured manifests, character reuse, dry-run/no-spend thinking, and explicit credit ceilings belong in production design.
- Caution: unofficial automation requires security and account-risk review before use. License observed: MIT.

### GTAI-1/flow-mcp

- Link: https://github.com/GTAI-1/flow-mcp
- What it is: Flow control from agent clients and a local control panel.
- What we learned: operator visibility, control panels, and narration/voice choices are part of the production experience, not afterthoughts.
- Caution: verify authentication, transport, and update behaviour before connecting an account. License observed: ISC.

### crisng95/flowkit

- Link: https://github.com/crisng95/flowkit
- What it is: Agent-oriented Flow pipeline with browser extension and dashboards.
- What we learned: live production dashboards, visual consistency examples, and pipeline status help operators manage long sequences.
- Caution: extensions and dashboards expand the trust surface. License observed: MIT.

### we1jia/flow-studio

- Link: https://github.com/we1jia/flow-studio
- What it is: CLI and agent skill for Flow image/video work with hard budgets and JSON output.
- What we learned: quote first, run one shot at a time, make batches resumable, and verify results mechanically.
- Caution: budget claims must be tested against uncertain submissions. License observed: MIT.

### miyakejima/google-flow-mcp

- Link: https://github.com/miyakejima/google-flow-mcp
- What it is: MCP workflow for Flow video/image generation, account capability discovery, and media delivery.
- What we learned: agents should know what the account can actually do, and credit use should never be hidden.
- Caution: login bridges and session handling require careful review. License observed: MIT.

## Prompting, directing, and QA skills

### smixs/visual-skills

- Link: https://github.com/smixs/visual-skills
- What it is: AI film-director skills combining dramaturgy with model-specific prompt syntax.
- What we learned: story and blocking come before prompt syntax; each model needs its own phrasing discipline.
- Caution: license observed as CC-BY-4.0; attribution and license terms matter for adapted material.

### agbelemi/google-flow-scripting-skill

- Link: https://github.com/agbelemi/google-flow-scripting-skill
- What it is: Flow/Veo prompting skill focused on character consistency, storyboarding, and continuity.
- What we learned: production profiles, canonical references, visual storyboards, and script validation are reusable gates.
- Caution: use ideas as production practice; do not copy text without checking the current license. License observed: MIT.

### phatlines/googleflow-prompter

- Link: https://github.com/phatlines/googleflow-prompter
- What it is: Skill that turns a video idea into a Flow shot plan with paste-ready prompts.
- What we learned: a humanizer/review pass can catch vague shots before credits are spent.
- Caution: paste-ready prompts still need brand, dialect, and QA review. License observed: MIT.

### FW1201/google-flow-skill-for-education

- Link: https://github.com/FW1201/google-flow-skill-for-education
- What it is: Educational video production skill with genre presets, QA gates, and optional tooling.
- What we learned: genre presets plus multiple QA gates make repeatable educational production easier to teach and audit.
- Caution: optional external keys and engines need separate approval. License observed: MIT.

## Image prompt libraries and design workflows

### YouMind-OpenLab/nano-banana-pro-prompts-recommend-skill

- Link: https://github.com/YouMind-OpenLab/nano-banana-pro-prompts-recommend-skill
- What it is: Search and recommendation skill over a large Nano Banana prompt collection.
- What we learned: prompt discovery by use case and remix workflow are valuable; a cookbook should be organised by job, not by random examples.
- Caution: no clear license was observed in repository metadata during review, so do not copy its prompt collection. Write original examples.

### op7418/NanoBanana-PPT-Skills

- Link: https://github.com/op7418/NanoBanana-PPT-Skills
- What it is: Nano Banana skills for presentation images, slide visuals, and transitions.
- What we learned: presentation work needs slide-level composition, margins, and text-safe space, not only pretty images.
- Caution: no clear license was observed in repository metadata during review, so treat it as inspiration only and do not copy code or text.

### ZSeven-W/craft-flow

- Link: https://github.com/ZSeven-W/craft-flow
- What it is: Creative studio workflow using Flow credits with local editing concepts.
- What we learned: price checking before spend, layered editing, text handling, and timelines belong beside generation.
- Caution: verify permissions, privacy, and license terms before reuse or installation. License metadata was not treated as permission to copy.

## How Rawqi Flow Skills differs

Rawqi Flow Skills focuses on the production layer that should survive tool changes:

- Client brand identity before generation
- Consistent talking characters and saved voices
- Arabic dialect dialogue and Arabic text QA
- Social design systems with exact sizes and safe zones
- Approval, credit ceiling, sample-first, and no-blind-retry rules
- Original bilingual documentation and examples
- Execution adapters treated as optional and separately audited

## Attribution rule for contributors

If a contribution adapts material from another project, the Pull Request must name the source, link it, state its license, and explain what was adapted. If the license is missing or unclear, rewrite from first principles or do not submit the material.

## ملخص عربي

الصفحة دي قائمة قراءة ومراجع، مش توصية تثبيت. اتعلمنا من المشاريع دي أفكار زي فحص الكريديت قبل الصرف، تثبيت الهوية، الستوري بورد، بوابات الجودة، وتنظيم البرومبتات حسب الاستخدام. النصوص والبرومبتات والكود ما يتنسخوش إلا بترخيص واضح ونسب صحيح، والمشاريع من غير ترخيص واضح للإلهام فقط.
