---
name: social-design-posts
description: Plan, prompt, generate, review, and deliver branded social media designs with Google Flow and Nano Banana, including feed posts, stories, carousels, reel covers, article images, exact replicas, and multi-image campaign sets. Use when the user asks for client post designs, Arabic or bilingual social graphics, image prompts, design concepts, a dated content batch, or quality checks for generated marketing images.
---

# Social Design Posts

## Purpose

Turn an approved client brief and brand profile into social designs that are
readable, on-brand, correctly sized, and safe to publish. This skill covers
concept planning, Nano Banana prompting, generation gates, visual QA, naming,
and delivery.

Read the client's brand identity profile before designing. If no profile
exists, create or request the minimum identity decisions first: official logo,
colors, fonts, footer, people rules, format, and exact text.

## Non-negotiable rules

1. **Use the official logo file.** Attach or composite the real logo. Never ask
   the model to redraw it from a description when the file is available.
2. **Exact text means exact text.** Headlines, prices, phone numbers, URLs,
   dates, and claims must match the approved copy character for character.
3. **Do not invent client facts.** No invented offers, statistics, reviews,
   certifications, addresses, opening hours, or service promises.
4. **Confirm the approved model.** Use the model the user approved for the job.
   If it is unavailable or the tool substitutes another model, stop and report
   it; never downgrade silently.
5. **Sample before batch.** For a new client, style, format, or campaign
   direction, show a small sample and wait for approval before generating the
   full set, unless the user explicitly orders the full batch.
6. **Permission is scoped.** Approval to make or fix one image is not approval
   to redo the whole set. An explain-only request means explain and stop.
7. **Report blockers immediately.** If a limit, model change, account problem,
   or generation failure stops the batch, report completed count, remaining
   count, and the exact item where work stopped.

## Intake brief

Capture the brief in a compact record before writing prompts:

```yaml
design_brief:
  client_profile: "{{PROFILE_NAME_AND_VERSION}}"
  objective: "{{AWARENESS | SALES | EDUCATION | ANNOUNCEMENT | OTHER}}"
  audience: "{{AUDIENCE}}"
  platform: "{{FACEBOOK | INSTAGRAM | TIKTOK | LINKEDIN | WEBSITE | OTHER}}"
  format: "{{FEED | STORY | CAROUSEL | REEL_COVER | ARTICLE_IMAGE}}"
  size_px: "{{WIDTH}}x{{HEIGHT}}"
  ratio: "{{RATIO}}"
  mode: "{{EXACT_REPLICA | NEW_SET | SINGLE_DESIGN}}"
  headline_exact: "{{APPROVED_HEADLINE}}"
  supporting_line_exact: "{{APPROVED_SUPPORTING_LINE}}"
  call_to_action: "{{CTA_OR_NONE}}"
  required_elements: []
  forbidden_elements: []
  people_rules: "{{FROM_BRAND_PROFILE}}"
  logo_file: "{{OFFICIAL_LOGO_PATH}}"
  footer: "{{FOOTER_RULE}}"
  approved_model: "{{MODEL_NAME}}"
  credit_or_quota_cap: null
  delivery_folder: "{{DESTINATION}}"
```

Ask only for missing decisions that change the design, cost, or public claim.
State harmless assumptions plainly instead of hiding them.

## Choose the production mode

### Exact replica

Use this mode when the user wants the same design with new content.

- Start from the reference image itself whenever possible.
- Measure the reference before writing: canvas size, logo position and size,
  headline box, font size and weight, alignment, colors, footer height,
  margins, and icon order.
- Change only the named content. Preserve every other visual element.
- If an area must be cleaned before new text is added, compare the cleaned base
  against the reference zone by zone. Repair brightness or color drift before
  adding text.
- Copy existing footer icons and contact lines from the reference pixels when
  they are already correct. Do not retype or redraw them unnecessarily.
- Compare the final image against the reference at full size and thumbnail
  size.

An exact replica is not a new design with similar colors. If the user wants a
fresh scene or layout, classify it as a new set.

### New set

Use this mode for a campaign, dated calendar, or multi-image series.

- Plan the whole set before generating the first image.
- Keep only the approved branding constant: logo, footer system, typography,
  identity colors, and required information.
- Vary the scene, location, framing, action, shot scale, layout, and dominant
  scene color unless the brand profile requires a restrained identity palette.
- Reject a plan where two images share the same composition with swapped props
  or changed text. That reads as the same image twice.
- When each image must show a problem and a solution, state both clearly and
  keep on-image copy short enough to read at feed size.
- For dated batches, generate in date order and finish one day before starting
  the next. The day is the checkpoint if a limit appears.

### Single design

Use the same brief, concept, prompt, and QA discipline, but do not invent a
series system the user did not ask for.

## Concept stage

For a new campaign or an unclear direction, present three genuinely different
concepts before generation. Different means a different visual idea, not the
same layout in three colors.

Each concept should state:

- Visual scene or metaphor.
- Headline placement and hierarchy.
- Dominant color and lighting.
- Why it fits the audience and objective.
- Main risk, such as crowded text, weak contrast, or difficult anatomy.

Example structure:

```text
Concept A — Close-up problem/solution
Scene: hands inspecting the affected area, product/service cue nearby.
Layout: headline top, solution line under it, footer bottom.
Strength: immediate problem recognition.
Risk: hands require careful QA.
```

Wait for the user's choice when the brief asks for concepts. If the user has
already approved a reference or direction, do not restart the concept stage.

## Decide how text will be rendered

Choose one path before prompting:

### Text inside the generated image

Use when the model and reference style reliably render the required language
and the text is short.

- Keep the headline short, usually one or two lines.
- Quote the exact Arabic text inside the English prompt.
- Specify font weight, alignment, color, position, and safe margin.
- Avoid asking for long paragraphs, dense tables, or many small labels.
- Proofread every generated word at full size. A beautiful image with one
  wrong letter is not deliverable.

### Text composed after generation

Use when the copy is long, legally sensitive, frequently changed, or the model
keeps damaging Arabic letterforms.

- Prompt for a clean scene with reserved negative space for the headline.
- State that the reserved area must remain empty: no fake text, letters,
  numbers, signs, or watermark.
- Add headline, logo, footer, and CTA in a layout step with approved fonts.
- Keep the text editable so the client can revise copy without regenerating
  the scene.

### Hybrid

Generate the scene and simple headline area in the image tool, then composite
the official logo and footer afterward. This is often the safest path for
branded posts because the logo and contact block stay exact.

Record the chosen path in the job notes. Do not switch paths mid-batch without
telling the user.

## Nano Banana prompt structure

Write image prompts in detailed English. Keep Arabic only as the exact
in-image text, quoted verbatim. Do not translate the headline inside the prompt
unless the user asks for a translation.

Use this structure:

```text
Create a {{RATIO}} social media design for {{CLIENT_TYPE}}.
Scene: {{SPECIFIC_SCENE, SUBJECT, ACTION, LOCATION}}.
Composition: {{SHOT_SCALE, SUBJECT_POSITION, NEGATIVE_SPACE, HEADLINE_AREA}}.
Lighting and mood: {{LIGHTING, TIME, ATMOSPHERE}}.
Brand palette: {{APPROVED_COLORS_AND_ROLE_OF_EACH}}.
People rules: {{WHO_MAY_APPEAR, CLOTHING, FRAMING, WHO_MUST_NOT_APPEAR}}.
Logo: use the attached official logo exactly as supplied, unchanged, placed
{{POSITION}} with clear space and strong contrast. Do not redraw or recolor it.
Headline text, exactly as written: "{{ARABIC_HEADLINE}}"
Supporting line, exactly as written: "{{ARABIC_SUPPORTING_LINE}}"
Typography: {{FONT_STYLE, WEIGHT, ALIGNMENT, COLOR, MAX_LINES}}.
Footer: {{FOOTER_LAYOUT_AND_EXACT_ITEMS_OR_COMPOSE_LATER}}.
Safe zones: keep headline, logo, faces, product, and footer away from canvas
edges and platform UI areas.
Avoid: fake text, extra letters, distorted hands, extra fingers, duplicate
people, unapproved background people, watermark, clutter, low contrast.
```

Prompt-writing rules:

- Describe the scene like a photographer or art director, not as a pile of
  disconnected keywords.
- Name materials, textures, clothing, tools, and environment details that make
  the scene specific to the client's field.
- State where the eye should go first, second, and third.
- Reserve clean space for text instead of hoping the model leaves it.
- For recurring people, reuse the approved character reference and the same
  identity wording in every prompt.
- For product work, attach the real product reference when accuracy matters.
- For edits, state what changes and what must stay identical: subject,
  composition, pose, lighting, palette, background, text, logo, and style.
- If an image is mostly right, request a targeted edit instead of rerolling the
  whole design and losing the approved parts.

Short Arabic example inside an English prompt:

```text
Headline text, exactly as written: "المشكلة واضحة؟ الحل يبدأ من التشخيص"
Supporting line, exactly as written: "ابعت صورة وهنساعدك تختار الخطوة الصح"
```

Replace the example with approved client copy. Do not publish placeholder copy.

## Format guidance

Verify current platform requirements when exact delivery matters. Common
working sizes:

| Format | Size | Ratio | Notes |
|---|---:|---:|---|
| Square feed post | 1080 × 1080 | 1:1 | Strong thumbnail readability |
| Portrait feed post | 1080 × 1350 | 4:5 | More feed height; protect top/bottom |
| Story | 1080 × 1920 | 9:16 | Keep key content out of UI zones |
| Reel cover | 1080 × 1920 | 9:16 | Check center crop used in grids |
| Carousel slide | 1080 × 1350 | 4:5 | Same margins and footer system per slide |
| Article image | 1600 × 900 | 16:9 | Keep subject safe after CMS crop |
| Landscape ad/post | 1200 × 628 | ~1.91:1 | Keep text central and large |

For stories and vertical covers, keep the headline, face, logo, and CTA away
from the top profile area and bottom caption/button area. For carousels, each
slide must work alone and as part of the sequence; repeat slide numbers or
progress cues only when the brief requires them.

## Generation workflow

1. **Confirm the brief.** Client profile, format, size, mode, exact copy,
   model, cap, and delivery destination.
2. **Show the plan when required.** Concepts, dated list, prompts, or sample
   scope, according to the user's approval gate.
3. **Generate a sample.** For a new direction, make a small sample that shows
   the intended range of layout and color inside the brand rules.
4. **Review with the user.** Do not expand a sample into a batch before the
   required approval.
5. **Generate in order.** For dated work, complete one date at a time. Track
   done, remaining, current item, and any failed item.
6. **Save immediately.** Use final filenames from the start so a limit or
   interruption does not create an untracked pile of downloads.
7. **QA every image.** Use the checklist below before delivery.
8. **Deliver with a manifest.** List files, sizes, dates or slide order, model
   used, and any item that still needs a decision.

## Model, quota, and credit gates

- Confirm the exact approved model name in the tool before the first image.
- Record ratio, output count, resolution, and expected quota or credit use when
  the tool exposes them.
- If the quote exceeds the approved cap, stop before submitting.
- If the submission result is uncertain, reconcile the tool state before
  retrying. Do not create duplicate paid generations blindly.
- If a usage limit appears, report immediately: completed count, remaining
  count, last completed item, and next item waiting.
- Never claim generation started before the correct account, project, browser,
  or tool window is visibly open and verified.

## Visual QA checklist

Review the full set as a contact sheet first, then inspect each image at full
size. The contact sheet catches repetition; full size catches text and logo
defects.

For every image, check:

- [ ] Correct client, campaign, date, and format.
- [ ] Final pixel dimensions and ratio match the brief.
- [ ] Headline matches approved copy letter by letter.
- [ ] Supporting line, CTA, numbers, URL, and phone are exact.
- [ ] Arabic letterforms are connected correctly and readable.
- [ ] Official logo is unchanged, complete, sharp, and clearly visible.
- [ ] Logo contrast works against the background.
- [ ] Footer layout, icons, labels, and language are correct.
- [ ] Required information for the format is present.
- [ ] Headline, logo, face, product, and footer are inside safe zones.
- [ ] People rules pass across the whole frame, including background and edges.
- [ ] Hands, fingers, faces, teeth, tools, and product shapes look credible.
- [ ] No fake text, watermark, duplicate person, or accidental brand mark.
- [ ] Scene and layout differ enough from neighboring pieces in the set.
- [ ] Colors stay inside the approved palette policy.
- [ ] Thumbnail view still communicates the main message.
- [ ] File name and folder match the delivery manifest.

If an image fails, state the defect plainly. Fix only the failed item unless
the user approves a wider redo.

## Naming and delivery

Use predictable names that sort correctly:

```text
YYYY-MM-DD_client-slug_format_topic_v01.jpg
YYYY-MM-DD_client-slug_story_topic_v01.jpg
client-slug_carousel_topic_slide-01_v01.jpg
client-slug_article_topic_1600x900_v01.jpg
```

Delivery note template:

```text
Delivered: {{COUNT}} designs
Format: {{FORMAT_AND_SIZE}}
Model: {{APPROVED_MODEL}}
Folder: {{DESTINATION}}
Files:
- {{FILE_1}}
- {{FILE_2}}
QA: text, logo, footer, safe zones, people rules, dimensions checked
Open items: {{NONE_OR_LIST}}
Publishing: not published unless separately ordered
```

Saving designs to a workspace is not publishing them. Publish or schedule only
when the user explicitly orders that step.

## Stop rules

Stop and report when:

- Exact copy, logo, footer data, or people rules are missing.
- The reference mode is ambiguous: exact replica and new set require opposite
  treatment.
- The approved model is unavailable or silently replaced.
- The credit or quota quote exceeds the cap or cannot be read.
- The tool account, project, or browser profile is not the named one.
- A generated image contains a forbidden person, wrong claim, or damaged logo
  that cannot be fixed by a targeted edit.
- The user says stop. Stop generation and report the exact completed count.

A useful stop report names the blocker, completed items, remaining items, and
the smallest decision needed to continue.
