---
name: nano-banana-image-editing
description: Edit existing images with Nano Banana in Google Flow while preserving the approved person, product, logo, text, composition, and brand identity. Use for reference-guided edits, inpainting, outpainting, background replacement, product cleanup, relighting, before-and-after images, social adaptations, and Arabic text or logo repair where only a defined change may happen and everything else must stay locked.
---

# Nano Banana Image Editing

## Purpose

Use this skill when an existing image is the source of truth and the job is a controlled edit, not a fresh generation. The approved image, person, product, logo, packaging, and composition must survive the edit. Change only what the brief authorizes, prove the change with a sample, and inspect the result against the original before delivery.

This skill covers:

- Reference-guided image editing
- Inpainting and object removal or replacement
- Outpainting and aspect-ratio adaptation
- Background replacement and scene extension
- Product cleanup, relighting, colour correction, and shadow repair
- Person, wardrobe, pose, and environment changes that preserve identity
- Text, logo, label, and packaging protection or repair
- Before-and-after and comparison layouts
- Social post, story, thumbnail, and article-image adaptations

It does not replace a brand-identity skill, a social-design skill, or a product-video skill. Load the approved brand profile first when the image belongs to a client or recurring brand.

## Non-negotiable rules

1. **The source image outranks the prompt.** If the prompt and source conflict, preserve the source unless the user explicitly approved that exact change.
2. **One edit objective per pass.** Do not combine background replacement, face change, text rewrite, product redesign, and relighting in one request.
3. **Lock identity before editing.** Name what must not change: face, body, product shape, label, logo, colours, text, hands, props, camera angle, and composition.
4. **Official assets stay official.** Never ask the model to redraw a logo, label, package, certificate, or product from a description when an official file exists.
5. **Arabic text is verbatim.** Copy approved Arabic exactly, including spelling, punctuation, numbers, and line breaks. Never let the model paraphrase it.
6. **Sample before batch.** Approve one representative edit before applying the same instruction to a set.
7. **No silent model change.** If the approved Nano Banana model is unavailable or limited, stop and report how far the batch reached.
8. **Compare against the original.** A beautiful result that changed the product or person is a failed edit.

## Intake

Collect or infer only from approved material:

```yaml
edit_job:
  source_image: "path-or-reference"
  objective: "the single change required"
  output_use: "post | story | thumbnail | article | product page | print"
  output_size: "1080x1350"
  model_approved: "named Nano Banana model"
  credit_ceiling: 0
  preserve:
    - "person identity and face"
    - "product shape, colour, label, and logo"
    - "camera angle and composition"
  change:
    - "replace the background with a clean studio setting"
  forbidden:
    - "no new people"
    - "no generated logo"
    - "no extra text"
  exact_text: []
  references: []
  sample_required: true
```

Ask only for missing facts that change the result: the exact edit, output size, whether identity/product must be preserved, and any exact text. Do not ask the user to repeat information already visible in the source or brand profile.

## Reference roles

Assign every reference a single role. Mixed roles cause identity drift.

| Role | Meaning | Prompt language |
|---|---|---|
| Source image | The image being edited | "Edit Image 1 only." |
| Identity reference | Face/person to preserve | "Preserve the exact person from Image 1." |
| Product reference | Exact product/package | "Keep the product from Image 1 unchanged." |
| Style reference | Lighting, colour, mood, finish | "Match only the lighting and colour grade of Image 2." |
| Composition reference | Layout or camera framing | "Match only the composition of Image 2." |
| Background reference | Environment to place behind subject | "Use Image 2 only as the background environment." |
| Logo asset | Official transparent logo | "Composite the supplied logo unchanged; do not redraw it." |
| Text asset | Approved text or layout | "Use this exact text; do not rewrite it." |

When several references are used, state the priority:

```text
Image 1 is the source and identity/product authority.
Image 2 is a lighting reference only; do not copy its person, product, text, or composition.
Image 3 is the official logo asset; place it unchanged.
```

Never upload private client assets to a public repository or prompt library. Keep production references in the approved private workspace.

## Edit decision tree

Choose the smallest operation that solves the brief:

1. **Cleanup only:** remove dust, distractions, wires, spots, or minor defects.
2. **Local replacement:** replace one object, garment colour, background element, or surface.
3. **Relight/regrade:** keep geometry and identity; change light direction, contrast, colour temperature, or shadow softness.
4. **Background replacement:** preserve subject edges, hair, hands, product, reflections, and contact shadows.
5. **Outpaint:** extend the canvas while preserving horizon, perspective, lighting, texture, and safe zones.
6. **Reframe:** adapt to a new aspect ratio without cutting faces, hands, product, logo, or text.
7. **Text/logo repair:** prefer compositing official assets in layout software when exactness matters.
8. **Full regeneration:** use only when the source is a rough reference and identity/product preservation is not required. Say so explicitly before spending credits.

## Prompt structure

Write the editing prompt in detailed English. Keep Arabic dialogue or in-image Arabic verbatim inside quotation marks.

```text
Edit Image 1. [Single objective].

Preserve exactly:
- [person/product/logo/text/composition locks]

Change only:
- [authorized change]

Visual execution:
- [lighting, perspective, materials, shadows, colour, realism]

Constraints:
- [forbidden additions, people, text, logo, distortion]

Output:
- [aspect ratio, crop, safe zones, clean edges, no watermark]
```

### Example: background replacement

```text
Edit Image 1. Replace only the background with a bright, clean studio environment with a soft warm-grey backdrop.

Preserve exactly:
- the same person, face, expression, hands, wardrobe, and pose
- the same product shape, colour, label, logo, and position
- the same camera angle, crop, and subject scale

Change only:
- the background and the contact shadow beneath the product

Visual execution:
- soft daylight from camera-left
- realistic hair and hand edges
- a natural soft shadow that grounds the product

Constraints:
- no new people, props, text, watermark, or generated logo
- do not redesign the product or packaging

Output: vertical 4:5 image, subject fully inside the safe area.
```

### Example: Arabic text protection

```text
Edit Image 1. Clean the background and increase contrast slightly.

Preserve the Arabic headline exactly as written:
"نتيجة أوضح من أول مرة"

Do not rewrite, translate, reorder, or add Arabic text. Preserve the supplied logo unchanged. If exact text cannot be preserved, leave a clean empty text area for later layout instead of inventing lettering.
```

## Inpainting

For inpainting or local repair:

- Define the region in words: object, location, and boundary.
- State what should appear there after removal: wall, table surface, skin, fabric, sky, floor, or background continuation.
- Protect nearby edges: fingers, hair, jewellery, product label, logo, text baseline, and horizon.
- Match grain, focus, lighting, perspective, and colour of the surrounding area.
- Inspect at 100% zoom for smearing, repeated texture, ghost outlines, and invented details.

Prompt pattern:

```text
Remove only the [object] at [location] in Image 1. Reconstruct the [surface/background] behind it so the area matches the surrounding texture, focus, lighting, and perspective. Preserve [nearby protected details] exactly. Do not change anything outside that region.
```

## Outpainting and reframing

Before extending an image, record:

- Original and target aspect ratios
- Which edges may expand
- Subject safe zone
- Horizon and vanishing point
- Lighting direction and shadow behaviour
- Areas reserved for headline, logo, footer, or platform UI
- Details that must not be invented near the subject

Outpaint in stages when the extension is large. A small extension with correct perspective is better than one dramatic extension that bends the room, duplicates objects, or changes the subject.

Check platform safe zones after reframing. Faces, hands, product, logo, price, phone number, and call to action must not sit under profile icons, captions, buttons, or story reply areas.

## Person preservation

When a person must remain the same:

- Use the clearest approved reference.
- Lock face shape, skin tone, age impression, hair, expression, body proportions, hands, and wardrobe unless one is the authorized change.
- Specify shot size and camera angle so the edit does not become a close-up.
- Require exactly two hands when both should be visible; check fingers, wrists, jewellery, and held props.
- Do not add a second person, reflection person, poster person, or background face unless approved.
- Compare ears, eyes, teeth, hairline, hands, and clothing details against the source.

If identity drifts, do not keep prompting random variations. Return to the source, simplify the edit, strengthen the preservation block, and regenerate one sample.

## Product preservation

When a product must remain exact:

- Lock silhouette, proportions, cap/lid, label layout, logo, colour, material, reflections, and readable text.
- State whether the product is handheld, on a surface, floating, or in use.
- Preserve contact shadows and reflections that make it sit naturally in the scene.
- Do not invent flavours, sizes, certifications, ingredients, claims, or packaging variants.
- For e-commerce or packaging accuracy, composite the official product photo or label whenever generation cannot hold detail.

A lifestyle scene may be generated around the product, but the product itself should remain the approved asset whenever commercial accuracy matters.

## Text, logo, and label handling

Use this order of preference:

1. **Composite official assets** in layout/editing software for exact logo, label, price, phone, and legal text.
2. **Generate a clean text-free image**, then add Arabic text and logo in layout.
3. **Generate text inside the image** only when the model and sample prove letter-by-letter accuracy.
4. **Repair generated text** only when the source text is already approved and the repair area is small.

Proofread Arabic letter by letter, including dots, hamza, teh marbuta, numbers, punctuation, and word order. Check that the logo is not stretched, recoloured, cropped, outlined, or given a fake shadow.

Example exact footer:

```text
Preserve this footer exactly:
"اطلب الآن | example.com"
Do not add a phone number, price, badge, or extra line.
```

## Before-and-after images

For before-and-after work:

- Use the same subject, angle, crop, lighting, and scale on both sides unless the comparison requires a documented difference.
- Label sides only with approved words, for example: "قبل" and "بعد".
- Do not exaggerate results, invent damage, alter skin/body/product unfairly, or imply a claim the client cannot substantiate.
- Keep the divider clean and align eyes, product edges, horizon, and baseline.
- Record whether both sides are real source images, edited images, or generated illustrations. Never present a generated illustration as a real result.

## Batch editing

For a set:

1. Group images by edit type and risk.
2. Approve one sample from the hardest group.
3. Freeze the preservation block and prompt template.
4. Record source file, reference roles, prompt version, model, output size, and credit ceiling for every item.
5. Generate in small batches and inspect before continuing.
6. Stop the batch if identity, product, text, or logo drift repeats.
7. Never retry an uncertain paid submission before checking whether it was accepted or billed.

Use consistent names:

```text
brand_campaign_edit-01_source.jpg
brand_campaign_edit-01_v1.jpg
brand_campaign_edit-01_approved.jpg
```

## QA checklist

### Identity and product

- [ ] Same person, face, age impression, hair, expression, and body proportions
- [ ] Exactly the approved number of people
- [ ] Hands, fingers, wrists, and held props are correct
- [ ] Product shape, colour, label, logo, and packaging are unchanged
- [ ] No invented claim, badge, certification, price, or variant

### Edit quality

- [ ] Only the authorized area changed
- [ ] Edges around hair, hands, product, and transparent objects are clean
- [ ] Lighting, shadows, reflections, focus, grain, and perspective match
- [ ] No ghosting, smearing, repeated texture, or duplicated objects
- [ ] Outpainted areas continue the scene naturally

### Text and layout

- [ ] Arabic text matches letter by letter
- [ ] Logo is official, unchanged, readable, and not distorted
- [ ] Footer, phone, website, and call to action are exact
- [ ] Output size and aspect ratio are correct
- [ ] Safe zones are clear for the destination platform

### Delivery

- [ ] Compared side by side with the source
- [ ] File name and version are recorded
- [ ] Model, prompt version, and credit use are recorded
- [ ] Approved file is separated from drafts and rejects

## Failure handling

- **Face drift:** simplify the edit, use a stronger identity reference, reduce scene change, regenerate one sample.
- **Product drift:** composite the official product or label; do not accept a near-match for commercial use.
- **Arabic text errors:** remove generated text and add approved text in layout.
- **Bad edges:** reduce background contrast, request softer natural edges, or mask/composite manually.
- **Extra people or props:** restate the forbidden list and simplify the environment.
- **Uncertain submission:** reconcile status and billing before any retry.
- **Model limit:** stop, report completed count, remaining count, and exact blocker. Do not silently switch models.

## Delivery record

```markdown
# Image Edit Record

- Source:
- Objective:
- Reference roles:
- Model:
- Prompt version:
- Output size:
- Credits used:
- Sample approved by:
- QA result:
- Approved file:
- Rejected versions and reason:
```
