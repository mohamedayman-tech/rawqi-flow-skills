---
name: flow-prompt-director
description: Direct and repair Google Flow, Veo, and Nano Banana prompts by deciding the story, shot, mode, and model before writing prompt syntax. Use when a user gives a rough idea, script, product brief, reference image, or failed generation and needs a production-ready prompt, JSON prompt pack, model/mode recommendation, humanizer review, or targeted prompt repair without wasting credits.
---

# Flow Prompt Director

## Purpose

Turn an idea into a generation decision, then into a precise prompt. A good prompt is not a pile of adjectives. It is a directed moment: who is present, what changes, where it happens, how the camera sees it, what is heard, and what must never appear.

Use this skill before generation, before a batch, and after a failed result. Pair it with a brand profile when identity matters, with a storyboard when several shots must connect, and with Arabic QA when dialogue or in-image Arabic text is present.

## Non-negotiable rules

1. **Dramaturgy before syntax.** Decide the beat, conflict, reveal, or information gain before choosing camera words.
2. **One generation, one clear job.** Each clip or image must have one primary subject, one readable action, and one intended viewer takeaway.
3. **Mode before model.** Choose text-to-video, image-to-video, frames, ingredients/references, extension, or still image before naming a model.
4. **Approval before paid generation.** Present the prompt pack, model, aspect ratio, duration, and credit ceiling for approval when credits will be spent.
5. **Sample before batch.** Prove identity, motion, voice, and text on one item before scaling.
6. **No silent downgrade.** If the approved model or mode is unavailable, stop and report the change instead of substituting quietly.
7. **No blind retry.** If a paid submission state is uncertain, reconcile it before generating again.
8. **Verbatim audience language.** Keep approved Arabic dialogue and in-image Arabic text exactly as written. Prompt instructions around them may be English.
9. **Official assets stay official.** Never ask a generator to redraw a logo, label, package, or signature from a description when an official asset exists.
10. **Repair one cause at a time.** Change the smallest prompt element that addresses the observed failure, then compare.

## Intake

Collect only what changes the generation decision:

```yaml
goal: "What should the viewer understand, feel, or do?"
audience: "Who is this for?"
format: "9:16 reel | 16:9 video | 1:1 post | 4:5 post | story | thumbnail"
duration_seconds: 8
subject: "Person, product, place, object, or abstract idea"
identity_assets: []
reference_images: []
must_show: []
must_never_show: []
dialogue_verbatim: ""
in_image_text_verbatim: ""
brand_profile: ""
model_preference: ""
credit_ceiling: null
delivery: "One clip | scene pack | image | image set"
```

Ask a question only when the answer changes mode, identity, safety, cost, or the central action. Otherwise state a sensible assumption and proceed to a reviewable prompt.

## Step 1: Direct the moment

Write a one-sentence director's intent:

> In one readable moment, **[subject]** does **[visible action]** in **[specific place]**, causing **[change/reveal]**, while the camera **[movement]** and the audience hears **[sound/dialogue]**.

Then check:

- Can the action be understood with the sound off?
- Is there a visible beginning, middle, and end inside the clip duration?
- Does the subject have something specific to do with hands, body, product, or environment?
- Is the emotional turn visible rather than merely named?
- Is the frame readable at phone size?
- Does the shot earn its duration, or is it only decorative?

Weak intent: "A beautiful cinematic video about success."

Directed intent: "A shop owner opens the shutter at dawn, sees the first customer waiting, smiles with relief, and switches on the warm interior lights while the camera pushes in from the street."

## Step 2: Choose the mode

| Need | Preferred mode | Why |
|---|---|---|
| New scene from description | Text-to-video | Maximum freedom when identity is not locked |
| Animate an approved still | Image-to-video | Preserves composition, product, or character design |
| Exact opening and closing composition | Start/end frames | Controls transformation and continuity |
| Recurring character, product, wardrobe, or place | Ingredients/references | Reuses approved visual identity |
| Continue a successful clip | Extend | Preserves motion and scene state |
| Poster, post, thumbnail, product still | Still image | Cheaper iteration and stronger layout control |
| Text-heavy design | Still image plus layout compositing | Keeps Arabic text, logo, and footer exact |

Do not use a video mode to solve a layout problem. Do not use a still-image workflow when motion, lip sync, or temporal continuity is the actual requirement.

## Step 3: Choose the model

Choose by job, not habit:

- **Fast draft model:** blocking, composition, motion feasibility, low-cost exploration.
- **Quality video model:** final character performance, complex motion, dialogue, product realism.
- **Image model with strong editing:** identity-preserving changes, product scenes, layout exploration.
- **Upscale/finish pass:** only after the approved generation is already correct.

Record the exact approved model name in the production record. Model names, prices, durations, and limits change; verify the live interface before a paid run. Never promise a credit cost from memory.

## Step 4: Prompt anatomy

Build prompts in this order:

1. **Format and shot:** aspect ratio, shot size, lens feel, camera height.
2. **Subject identity:** age range, appearance, wardrobe, product details, or reference role.
3. **Action:** one physical verb chain with a visible result.
4. **Environment:** specific place, time, weather, props, background activity.
5. **Camera:** static, push-in, pull-back, pan, tilt, tracking, handheld, orbit; include speed and endpoint.
6. **Light and colour:** source, direction, contrast, palette, time of day.
7. **Performance:** facial expression, gesture, energy, gaze direction.
8. **Audio:** dialogue verbatim, voice direction, ambience, music, silence.
9. **Continuity:** what must match the reference or previous shot.
10. **Constraints:** people count, hands, props, text, logo, forbidden elements.

### Video prompt template

```text
[Aspect ratio], [shot size], [camera height/lens feel].
[Subject identity] in [specific environment].
[Subject] [one clear action chain] so that [visible result].
Camera [movement] from [start framing] to [end framing].
Lighting: [source, direction, contrast]. Colour palette: [palette].
Performance: [expression, gaze, gesture, energy].
Audio: [ambience/music]. Dialogue, spoken naturally and continuously: "[verbatim dialogue]"
Continuity: [identity, wardrobe, prop, place details that must not change].
Constraints: [people count], [hand/prop rules], no generated logo, no extra text, no watermark.
```

### Image prompt template

```text
[Aspect ratio and use], [composition], [subject identity/product].
[Pose or arrangement] in [specific environment], with [foreground/midground/background].
Camera/framing: [distance, angle, negative space for layout].
Lighting: [source and mood]. Palette: [brand-safe colours].
Exact in-image text, spelled character for character: "[verbatim text]"
Layout-safe area: [where headline/logo/footer will sit].
Constraints: [people rules], official logo added later, no invented brand marks, no extra words.
```

## JSON prompt pack

Use JSON when an agent, spreadsheet, or batch runner will consume the prompts:

```json
{
  "project": "Example production",
  "goal": "Viewer takeaway",
  "format": "9:16",
  "mode": "ingredients",
  "model": "approved-model-name",
  "credit_ceiling": 10,
  "identity_block_verbatim": "Exact recurring subject description.",
  "style_block_verbatim": "Exact recurring visual style.",
  "items": [
    {
      "id": "scene-01",
      "purpose": "Hook",
      "shot": "Wide waist-up shot, eye-level",
      "action": "Subject lifts the product, turns it toward camera, and smiles",
      "environment": "Bright workshop bench with tools softly out of focus",
      "camera": "Slow push-in, ending in a medium close-up",
      "lighting": "Soft window light from camera left",
      "dialogue_verbatim": "لو المنتج بيضيع وقتك كل يوم، الحل بيبدأ من هنا",
      "audio": "Natural room tone, continuous confident delivery",
      "constraints": [
        "Exactly one person",
        "Exactly two hands",
        "No generated logo",
        "No on-screen text"
      ]
    }
  ]
}
```

Keep identity and style blocks byte-for-byte stable across a series unless the user approves a change. Put scene-specific variation in action, environment, and camera fields.

## Humanizer checks

Review the prompt as a director, not as a keyword collector:

- **Generic adjectives:** Replace "amazing, stunning, ultra-cinematic" with visible evidence.
- **Impossible simultaneity:** One person cannot run, type, drink, wave, and deliver a long line in eight seconds.
- **Camera contradiction:** A locked-off shot cannot also orbit and crash-zoom.
- **Emotion without behaviour:** "He is confident" is weaker than "he squares his shoulders, looks into lens, and nods once."
- **Environment soup:** Too many props compete with the subject. Name three meaningful details maximum.
- **Dialogue overload:** If the line cannot be spoken naturally in the duration, shorten the line or split the scene.
- **Negative-prompt dependence:** State the desired frame positively first; use constraints for true prohibitions.
- **Reference ambiguity:** Say what each reference controls: face, wardrobe, product, place, or style.
- **Text risk:** Long Arabic headlines inside a generated image need exact-text QA or later compositing.
- **Brand drift:** Colours, wardrobe, logo, footer, and people rules must match the approved profile.

### Humanizer rewrite example

Weak:

```text
A cinematic amazing man talking about a product in a beautiful place, dynamic camera, high quality.
```

Directed:

```text
9:16, wide waist-up shot at eye level. A man in his thirties wearing a navy work shirt stands beside a tidy workbench, lifts a small metal tool with his right hand, and turns it toward the camera while speaking. Slow push-in. Soft daylight from the left, shallow depth of field, tools visible but blurred behind him. Natural confident delivery: "الأداة الصح بتختصر عليك نص الشغل". Exactly one person, exactly two hands, no generated logo, no on-screen text.
```

## Dialogue direction

- Write dialogue in the audience's spoken language, not formal written language, when natural speech is required.
- Keep one flowing thought per short clip when pauses would break performance.
- Put the line in quotation marks and label it verbatim.
- Direct pace and emotion outside the quotation marks.
- Avoid words the voice repeatedly mispronounces; replace them with spoken equivalents after Arabic QA.
- Do not add stage directions inside the spoken line.

Example:

```text
Audio: saved character voice, warm Egyptian Arabic, continuous conversational delivery with no pauses between clauses. Dialogue verbatim: "أنا جربت الحل ده بنفسي، وفرق معايا من أول مرة"
```

## Reference direction

For every reference, assign one job:

```yaml
references:
  - file: "character-front.png"
    controls: "Face, hair, age, skin tone"
  - file: "wardrobe.png"
    controls: "Shirt colour and style only"
  - file: "product.png"
    controls: "Product shape, label placement, material"
  - file: "location.png"
    controls: "Room layout and background"
```

If references conflict, state priority explicitly. Identity references outrank style references. Official product and logo assets outrank generated approximations.

## Prompt repair

Diagnose before rewriting:

| Failure | Likely cause | Smallest repair |
|---|---|---|
| Face changes | Weak identity block or conflicting references | Reuse verbatim identity block; reduce competing people/style references |
| Extra hand/finger | Complex hand action, occlusion, fast gesture | Simplify gesture, keep hands visible, slow the action |
| Prop disappears | Prop not named in action and constraints | Put prop in hand, action, and continuity fields |
| Camera drifts | Vague movement language | Name start frame, movement, speed, and end frame |
| Dialogue rushed | Line too long for duration | Shorten line or split scene; do not ask for faster speech |
| Wrong pronunciation | Ambiguous or risky word | Replace word, add spoken spelling only if tested, rerun sample |
| Arabic text distorted | Too much generated text | Shorten text or composite text later |
| Background takes over | Environment more specific than subject | Reduce props, blur background, enlarge subject |
| Product deformed | Product asked to rotate/transform too much | Use approved still, gentler motion, start/end frames |
| Logo invented | Generator asked to create brand mark | Remove logo from generation; composite official asset |

### Repair record

```yaml
item: "scene-03"
version_failed: 2
observed_failure: "Phone leaves the left hand after two seconds"
probable_cause: "Gesture instruction conflicts with holding the phone"
single_change: "Left hand stays low holding the phone; only the right hand gestures"
unchanged: ["identity", "dialogue", "camera", "environment", "model"]
next_step: "Generate one sample within the approved ceiling"
```

## Pre-generation gate

Do not generate until these are explicit:

- [ ] Goal and viewer takeaway
- [ ] Mode and model
- [ ] Aspect ratio and duration
- [ ] Identity/reference roles
- [ ] Final prompt or prompt pack
- [ ] Dialogue/text verbatim
- [ ] Constraints and forbidden elements
- [ ] Sample scope
- [ ] Credit ceiling
- [ ] Reviewer and approval

## Delivery

Deliver:

1. Director's intent in one sentence.
2. Mode/model recommendation with reason.
3. Final prompt or JSON pack.
4. Humanizer notes: what was removed or clarified.
5. Risks: identity, hands, text, pronunciation, cost.
6. Sample plan and credit ceiling.
7. Repair path if the sample fails.

Never present an untested prompt as guaranteed. Present it as a directed, reviewable production decision.
