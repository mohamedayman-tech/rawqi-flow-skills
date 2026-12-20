# Prompt Cookbook

## كتاب أمثلة البرومبتات

Original, adaptable prompt patterns for Google Flow image and video work. Replace bracketed fields with approved brand-profile values. Keep dialogue and in-image text verbatim in the audience language; write the production prompt itself in detailed English.

## Prompt anatomy

A reliable video prompt contains:

1. **Identity block** — exact character/product/place description, reused verbatim.
2. **Shot** — framing, camera height, lens feel, movement.
3. **Action** — one readable physical action.
4. **Environment** — specific place, time, and background activity.
5. **Dialogue/audio** — exact line, voice, dialect, delivery.
6. **Style** — lighting, colour, realism level.
7. **Constraints** — people count, hands, props, text, logo, forbidden elements.

A reliable image prompt contains subject, composition, environment, lighting, style, exact text decision, logo/footer space, aspect ratio, and constraints.

## 1. Consistent talking character

```text
[CHARACTER BLOCK VERBATIM], alone in frame, wide waist-up shot at eye level.
He stands in [approved environment] and speaks directly to camera with calm,
confident energy. One natural hand gesture supports the line; both hands stay
visible and anatomically correct. [PROP RULE]. Continuous natural [dialect]
dialogue with no pauses between sentences: "[EXACT APPROVED LINE]"
Saved character voice. Realistic lighting, clean background, no second person,
no generated logo, no on-screen text.
```

QA: face identity, voice identity, pronunciation, exactly two hands, prop position, framing, background distractions.

## 2. Product hero video

```text
A premium product film of [PRODUCT] on [surface] in [environment]. Slow
push-in from a three-quarter angle. Soft directional light reveals [material]
and [key detail] without changing the label, shape, or colour. A hand enters
only to [single approved action], then leaves frame. No extra products, no
invented text, no logo redraw, no watermark.
```

QA: label accuracy, product geometry, colour, hand quality, reflections, final frame usefulness as a thumbnail.

## 3. Before / after transformation

```text
Start from the approved before frame. The camera stays locked while [subject]
transforms into the approved after state through [one clear physical process].
Lighting direction, background, and subject position remain consistent. End
held on the after state for a clean cut. No morphing faces, no extra objects,
no text.
```

Use Frames mode when both states must be exact. Do not promise a real-world result the brand cannot substantiate.

## 4. Explainer with visual metaphor

```text
A clear educational scene showing [concept] as [visual metaphor]. [Character
or object] performs [simple action] in [environment], making the cause and
effect readable without text. Bright, clean, realistic style. Camera moves
slowly from wide to medium. Narration in [language/dialect]:
"[EXACT APPROVED LINE]"
```

QA: concept accuracy, no misleading claim, narration timing, visual clarity at phone size.

## 5. Social reel hook

```text
Vertical social video, immediate visual hook in the first second: [surprising
but truthful action]. [Character/product] is large enough to read on a phone,
with safe space at top and bottom for captions added in editing. Fast but
stable camera movement, bright natural light, one idea only. Dialogue:
"[EXACT HOOK LINE]"
```

QA: first-frame readability, caption safe zones, no generated captions, hook matches the actual content.

## 6. Story scene with continuity

```text
[CHARACTER BLOCK VERBATIM] enters [location] carrying [prop]. Medium-wide
shot, camera tracks beside him at walking pace. He notices [story detail],
stops, and reacts with [specific emotion]. Wardrobe, hairstyle, prop, time of
day, and colour palette match the previous scene exactly. Ambient sound only,
no dialogue, no second person, no text.
```

QA: wardrobe, prop hand, screen direction, time of day, emotional beat, cut point.

## 7. Image-to-video repair

Use when a still is approved but motion failed:

```text
Animate only [approved motion]. Keep the subject's face, clothing, product
label, background, and composition unchanged. Camera remains [locked/slow
push-in]. Hands stay in their current position. No new people, objects, text,
or logo. End on a stable frame.
```

Change one variable from the failed attempt and record what changed.

## 8. Branded social post image

```text
Square social media design background for [brand]. [Scene that visualises the
problem] on one side and [visual solution] on the other, inside the brand
colours [colours]. Clean negative space at the top for a two-line headline
added in editing, and a calm footer band at the bottom for the official logo
and contact details. Photorealistic, bright, uncluttered. No generated text,
no generated logo, no watermark, no extra people.
```

Composite headline, official logo, phone, and website in editing when exactness matters.

## 9. Arabic headline image test

Only test generated Arabic text; do not assume it will pass.

```text
Poster design with the exact Arabic headline "[EXACT HEADLINE]" in large,
clear, correctly connected Arabic letters, centred in the upper third.
[Supporting scene]. Brand colours [colours]. No other words, no Latin letters,
no logo, no watermark.
```

QA letter by letter. If any letter, dot, or connection is wrong, switch to composited text instead of regenerating repeatedly.

## 10. Thumbnail

```text
High-contrast video thumbnail composition: [character/product] large on the
right, [visual problem] clearly visible on the left, simple background,
expressive but truthful emotion, strong rim light, empty space for a short
title added in editing. No generated text, no logo, no clutter.
```

QA at small size. If the idea needs a paragraph to explain, the thumbnail is not ready.

## 11. Presentation slide image

```text
Clean presentation visual explaining [one concept] through [diagram-like scene
or metaphor]. Minimal composition, generous margins, consistent icon-like
shapes, brand colours [colours], no words or numbers. Leave the left third
empty for slide text added later.
```

Generate the visual, not the whole slide, when text accuracy matters.

## 12. Product photo edit

```text
Edit this product photo only as follows: replace the background with [approved
background], keep the product shape, label, colours, shadows, and proportions
exactly unchanged, and add soft realistic contact shadow. No extra products,
no text, no logo changes, no beautification of the label.
```

QA by comparing edges, label, colour, and reflections against the original.

## 13. Character reference sheet

```text
Character reference sheet of [character description]: front view, three-quarter
view, side view, neutral expression, same wardrobe, same hairstyle, plain
light background, consistent proportions and lighting across all views. No
text, no logo, no extra characters.
```

Approve identity from the sheet before using it as a production reference.

## 14. Location reference

```text
Establishing image of [recurring location]: [layout], [key furniture/objects],
[time of day], [lighting], photorealistic, wide shot, no people, no readable
signs, no logo. This location must remain recognisable across scenes.
```

QA: layout logic, recurring objects, light direction, unwanted signs or brands.

## 15. Negative constraint block

Append only constraints that matter for the shot:

```text
Constraints: exactly [number] person/people; exactly two visible hands with
correct fingers; no extra limbs; no second person entering frame; no generated
logo; no watermark; no on-screen text unless quoted exactly; no product label
changes; no camera shake; no face morphing.
```

Long negative lists cannot rescue a contradictory positive prompt. Fix the shot design first.

## Dialect dialogue checklist

- Write dialogue as people actually speak, not as formal written prose.
- One flowing line per short clip when continuity matters.
- Read the line aloud at natural speed; if it does not fit, shorten it.
- Replace words the model repeatedly mispronounces with approved synonyms.
- Keep brand names in the spelling that produces the approved pronunciation.
- Approve the exact line before generation and QA the audio, not only the picture.

## ملخص عربي

الأمثلة دي قوالب أصلية قابلة للتعديل: شخصية ثابتة، منتج، قبل/بعد، شرح، ريل، قصة، إصلاح حركة، بوست، نص عربي، ثامبنيل، عرض تقديمي، تعديل منتج، ومراجع شخصية ومكان. البرومبت بالإنجليزية المفصلة، والحوار أو النص العربي حرفي ومعتمد، واللوجو الرسمي يتركب في المونتاج أو التصميم بدل ما يتولد.
