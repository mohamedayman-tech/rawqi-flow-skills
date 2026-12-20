---
name: client-brand-identity
description: Build, validate, and reuse a client brand profile for AI image and video production in Google Flow, Veo, and Nano Banana. Use before creating branded posts, stories, carousels, article images, character videos, or any client campaign asset; when the user provides a logo, colors, fonts, character, voice, platform sizes, safe zones, people rules, or brand restrictions; and whenever an agent must check that a planned generation matches the client's approved identity before spending credits.
---

# Client Brand Identity

## Purpose

Create one reusable, reviewable source of truth for a client's visual and
spoken identity. Every later image, design, or video should read this profile
instead of relying on memory, screenshots, or assumptions.

This skill does not invent a brand. It records what the client supplied,
marks what is still unknown, and stops generation when a missing decision
would change the result.

## Non-negotiable rules

1. **Use the official logo file as supplied.** Never redraw, recolor, stretch,
   crop into, trace, or ask an image model to recreate a logo from a verbal
   description when the real file is available.
2. **Never invent brand facts.** Colors, fonts, phone numbers, addresses,
   claims, prices, opening hours, character traits, and voice choices must come
   from the client, an approved reference, or an explicit user decision.
3. **Separate facts from preferences.** Record confirmed facts, approved
   examples, and open questions in different fields.
4. **Keep private data out of public work.** Use placeholders such as
   `{{CLIENT_NAME}}`, `{{PHONE}}`, and `{{WEBSITE}}` in templates and public
   repositories. Store real client data only in the client's private workspace.
5. **Do not silently change the approved model.** If the selected image or
   video model is unavailable, limited, or replaced by the tool, stop and
   report the exact state before generating.
6. **Do not spend credits to discover missing brand rules.** Resolve identity,
   format, text, people rules, and output size first.

## Inputs to collect

Collect only what the current job needs, but record it in a form the next job
can reuse.

### Brand basics

- Client or brand name, including the exact Arabic and Latin spellings.
- Industry and audience.
- One-sentence positioning statement.
- Tone of voice: formal, friendly, expert, playful, premium, urgent, or another
  client-approved description.
- Languages used in public content and which language leads.
- Approved tagline, if any, copied character for character.
- Claims that may be used and claims that must never be used.

### Logo and visual identity

- Official logo files: primary, secondary, icon-only, light, dark, and
  transparent versions when available.
- Minimum clear space around the logo.
- Minimum readable logo size for post, story, and video use.
- Allowed logo placements and placements to avoid.
- Backgrounds on which the logo remains readable.
- Whether a neutral halo, plate, or shadow may be added behind the unchanged
  logo to preserve contrast.
- Watermark policy, if different from the logo policy.

### Colors

Record colors by role, not as an unstructured list:

| Role | Value | Use | Notes |
|---|---|---|---|
| Primary | `#000000` | Headers, key shapes | Replace with approved value |
| Secondary | `#000000` | Supporting shapes | Replace with approved value |
| Accent | `#000000` | CTA, highlights | Use sparingly if required |
| Background light | `#FFFFFF` | Light layouts | Check logo contrast |
| Background dark | `#000000` | Dark layouts | Check text contrast |
| Text on light | `#000000` | Headlines and body | Must remain readable |
| Text on dark | `#FFFFFF` | Headlines and body | Must remain readable |

Also record:

- Colors that must dominate.
- Colors that may vary between campaign pieces.
- Colors that are forbidden or reserved for warnings.
- Whether every design must stay inside a restrained identity palette or may
  use a different dominant scene color while keeping brand elements constant.

### Typography

- Headline font family and weight.
- Body font family and weight.
- Arabic font, Latin font, and fallback order.
- Headline alignment, line spacing, and maximum number of lines.
- Minimum readable text size at final delivery dimensions.
- Rules for numbers, Latin words, URLs, and phone numbers inside Arabic text.
- Whether text is generated inside the image, composed later in a layout tool,
  or decided case by case.

Never substitute a similar-looking font silently when the approved font is
available. If it is unavailable, record the substitute and get approval for
client-facing work.

### Character and voice

When a recurring character exists, record:

- Character name and role.
- Reference images or saved character/entity identifier, stored privately.
- Face, age range, hair, wardrobe, accessories, and distinguishing features.
- Personality and speaking style.
- Approved voice name or saved voice reference.
- Language and dialect, with examples of words that sound right and wrong.
- Required props, such as a phone, tool, product, or document.
- Hand, framing, and movement rules for video.
- Whether other people may appear, and in what roles.

Do not create a replacement character or choose a new voice for an established
series without explicit approval.

### People and scene rules

Record these rules explicitly; do not leave them to model defaults:

- Who may appear: adults, young adults, children, professionals, customers, or
  another approved group.
- Who must not appear anywhere in the frame, including background and edges.
- Clothing, modesty, safety equipment, uniforms, and cultural requirements.
- Settings that fit the brand and settings that do not.
- Products, tools, animals, vehicles, or props that must be accurate.
- Actions that must never be shown.
- Whether faces may be close to camera or must remain in a wider shot.
- Hand-count and anatomy checks for generated people.

Example placeholder:

```yaml
people_rules:
  allowed: ["adult professionals", "adult customers"]
  forbidden: ["unapproved background people"]
  clothing: "{{CLIENT_CLOTHING_RULE}}"
  framing: "waist-up or wider unless the brief says otherwise"
```

### Footer and contact block

Define the footer as a reusable unit:

- Logo position.
- Phone or WhatsApp placeholder.
- Website and social handle placeholders.
- Address or service-area line, only when approved.
- Opening-hours badge, only when approved.
- Icon style and order.
- Background, divider, spacing, and text sizes.
- Which formats require the full footer and which require a reduced version.

All pieces in one post or one dated set should share the same footer treatment
unless the brief explicitly asks for variation between posts.

## Platform sizes and safe zones

Platform specifications change. Treat the table below as a starting point,
verify current requirements when exact delivery matters, and record the
client's approved sizes in the brand profile.

| Format | Common working size | Ratio | Safe-zone guidance |
|---|---:|---:|---|
| Square feed post | 1080 × 1080 | 1:1 | Keep text and logo away from edges |
| Portrait feed post | 1080 × 1350 | 4:5 | Protect headline and footer from crop |
| Story / Reel cover | 1080 × 1920 | 9:16 | Keep key content out of top and bottom UI areas |
| Landscape post | 1200 × 628 | ~1.91:1 | Keep essential text in the central area |
| Video landscape | 1920 × 1080 | 16:9 | Keep captions and logo inside title-safe area |
| Video vertical | 1080 × 1920 | 9:16 | Avoid platform buttons and caption zones |
| Article hero | 1600 × 900 | 16:9 | Keep subject readable after CMS crops |
| Carousel slide | 1080 × 1350 | 4:5 | Repeat safe margins on every slide |

Safe-zone rules:

- Use a visible margin on all sides; do not place text against the canvas edge.
- For vertical video and stories, reserve the top for profile/platform UI and
  the bottom for captions, buttons, and progress indicators.
- Check the design at thumbnail size. If the headline cannot be read quickly,
  simplify it or increase contrast and size.
- When a platform may crop a preview, keep the subject, headline, logo, and
  footer inside the crop-safe center.
- Record the final exported pixel size, not only the generation ratio.

## Brand profile template

Use YAML for a human-editable profile. JSON is acceptable when another tool
needs to consume it.

```yaml
brand_profile:
  version: 1
  status: draft # draft | approved | archived
  client:
    name_ar: "{{CLIENT_NAME_AR}}"
    name_en: "{{CLIENT_NAME_EN}}"
    industry: "{{INDUSTRY}}"
    audience: "{{AUDIENCE}}"
    positioning: "{{ONE_SENTENCE_POSITIONING}}"
    tone: ["{{TONE_1}}", "{{TONE_2}}"]
    languages: ["ar", "en"]

  logo:
    primary_file: "{{PATH_TO_OFFICIAL_LOGO}}"
    transparent_file: "{{PATH_TO_TRANSPARENT_LOGO}}"
    light_file: null
    dark_file: null
    clear_space: "{{CLEAR_SPACE_RULE}}"
    minimum_width_px: null
    allowed_placements: ["top-right", "footer"]
    forbidden_changes: ["redraw", "recolor", "stretch", "add effects"]

  colors:
    primary: "#000000"
    secondary: "#000000"
    accent: "#000000"
    background_light: "#FFFFFF"
    background_dark: "#000000"
    text_on_light: "#000000"
    text_on_dark: "#FFFFFF"
    palette_policy: "restrained" # restrained | flexible_scene_colors
    forbidden: []

  typography:
    headline_font: "{{HEADLINE_FONT}}"
    body_font: "{{BODY_FONT}}"
    arabic_font: "{{ARABIC_FONT}}"
    latin_font: "{{LATIN_FONT}}"
    headline_max_lines: 2
    text_rendering: "decide_per_job" # in_image | compose_later | decide_per_job

  character:
    enabled: false
    name: "{{CHARACTER_NAME}}"
    reference: "{{PRIVATE_REFERENCE_ID_OR_PATH}}"
    appearance: "{{APPEARANCE_BLOCK}}"
    wardrobe: "{{WARDROBE}}"
    personality: "{{PERSONALITY}}"
    voice: "{{SAVED_VOICE_REFERENCE}}"
    dialect: "{{DIALECT}}"
    required_props: []
    forbidden_changes: []

  people_rules:
    allowed: []
    forbidden: []
    clothing: "{{CLOTHING_RULE}}"
    framing: "{{FRAMING_RULE}}"

  footer:
    required: true
    phone: "{{PHONE}}"
    website: "{{WEBSITE}}"
    social_handle: "{{HANDLE}}"
    address: null
    hours: null
    layout: "{{FOOTER_LAYOUT}}"

  platforms:
    feed_square: { width: 1080, height: 1080, ratio: "1:1" }
    feed_portrait: { width: 1080, height: 1350, ratio: "4:5" }
    story: { width: 1080, height: 1920, ratio: "9:16" }
    video_landscape: { width: 1920, height: 1080, ratio: "16:9" }
    video_vertical: { width: 1080, height: 1920, ratio: "9:16" }

  claims:
    approved: []
    forbidden: []

  generation:
    approved_image_model: "{{MODEL_NAME}}"
    approved_video_model: "{{MODEL_NAME}}"
    credit_cap_per_job: null
    sample_before_batch: true
    silent_model_change_allowed: false

  open_questions: []
  approved_examples: []
  rejected_examples: []
```

## Workflow

### 1. Inspect the references

Read the logo files, approved examples, rejected examples, existing posts,
character references, and written rules before asking questions. Measure
important layout elements when an exact replica is expected: logo position,
headline area, footer height, margins, colors, and font sizes.

### 2. Draft the profile

Fill the template with confirmed values. Use `null`, an empty list, or an open
question for unknown values. Never fill a gap with a plausible invention.

### 3. Mark confidence

For each important field, know whether it is:

- **Confirmed:** supplied or approved by the client.
- **Observed:** visible in an approved reference.
- **Proposed:** suggested by the agent and awaiting approval.
- **Unknown:** not yet decided.

Only confirmed and observed values may drive a paid generation without a
warning. Proposed values need approval when they affect identity, cost, or
public claims.

### 4. Validate before generation

Run the validation checklist below. If a blocking item fails, stop and ask for
the missing decision or use a clearly labeled draft/sample path approved by
the user.

### 5. Freeze the job version

For a batch, record which profile version was used. If the client changes a
rule mid-batch, update the profile version and state which remaining pieces
use the new rule. Do not quietly mix old and new identity rules.

## Validation checklist

Before any paid image or video generation, confirm:

- [ ] The correct client profile and version are selected.
- [ ] The official logo file exists and opens correctly.
- [ ] Logo placement and contrast work on the planned background.
- [ ] Primary, secondary, accent, background, and text colors are defined.
- [ ] Headline and body fonts are available or an approved substitute is set.
- [ ] Exact headline and supporting text are approved character for character.
- [ ] Arabic spelling, punctuation, numbers, and Latin words have been checked.
- [ ] Character reference and saved voice are the approved ones, when relevant.
- [ ] People, clothing, framing, and background rules are explicit.
- [ ] Footer content is complete for the format and contains no invented data.
- [ ] Final pixel size, ratio, crop behavior, and safe zones are known.
- [ ] Approved model name is selected in the tool.
- [ ] Credit or quota cap for the job is known.
- [ ] Sample-first requirement is satisfied or explicitly waived by the user.
- [ ] Output folder, file naming, and delivery destination are known.
- [ ] No private client data will be copied into a public repository or prompt
      log that the client has not approved.

## Stop rules

Stop and report instead of generating when:

- The logo file is missing and the design requires the real logo.
- The headline, phone, price, claim, or hours are unconfirmed.
- The character or voice reference does not match the approved series.
- The tool changed the model, ratio, duration, or output count.
- The credit quote exceeds the approved cap or cannot be read.
- The brief conflicts with the brand profile.
- A forbidden person, claim, color, or scene would be required to complete the
  request as written.
- The account, project, browser profile, or workspace is not the one the user
  named for the job.

Report the blocker, what has already been completed, what remains, and the
smallest decision needed to continue.

## Model and credit gates

- Confirm the exact approved model before the first generation in a batch.
- Record model, ratio, duration, output count, and expected cost when the tool
  exposes them.
- Treat a missing or unreadable credit quote as a stop condition for paid work.
- Never retry an uncertain submission blindly; first reconcile whether the
  tool accepted it and whether credits were charged.
- A limit or blocker must be reported immediately with counts: completed,
  remaining, and the exact item where work stopped.

## Handoff format

When handing the profile to another agent or teammate, provide:

```text
Client profile: {{PROFILE_NAME}} v{{VERSION}}
Status: draft | approved
Logo: {{OFFICIAL_FILE}}
Palette policy: restrained | flexible scene colors
Character/voice: {{REFERENCE_OR_NONE}}
Formats: {{FORMATS}}
People rules: {{SHORT_SUMMARY}}
Open questions: {{LIST_OR_NONE}}
Generation gate: sample first, model {{MODEL}}, cap {{CAP}}
```

The receiving agent should read the full profile before generating, not rely
only on the handoff summary.
