---
name: general-flow-videos
description: Plan and produce general Google Flow/Veo videos for explainers, products, ads, stories, new characters, image-to-video, multi-shot sequences, and scene extension, with mode and model selection, storyboard, prompt pack, credit gates, QA, and assembly. Use when the video is not an established saved-voice talking-character series.
---

# General Flow Videos

Use this skill for general video generation in Google Flow/Veo: explainers,
product clips, advertisements, short stories, new characters, image-to-video,
multi-shot sequences, and extensions. Choose the production mode before
optimizing prompt wording. A polished prompt in the wrong mode still produces
the wrong video.

Write production prompts in detailed English. Keep dialogue, captions, and
required on-screen text in the exact language and spelling approved by the
user.

## Core principles

1. **Mode before prompt.** Decide text-to-video, image-to-video,
   reference-to-video, multi-shot, edit, or extend first.
2. **Storyboard before spend.** Lock beats, shots, duration, and continuity
   before paid generation.
3. **One clear action per clip.** Short generated clips fail when asked to do
   too many actions, camera moves, and dialogue turns at once.
4. **Continuity is written down.** Character, wardrobe, product, location,
   palette, lens language, and audio rules live in a continuity sheet.
5. **Sample before batch.** Prove the riskiest shot first: face, product,
   hands, text, physics, or dialogue.
6. **Credit gates are explicit.** Model, clip count, quote when available,
   and cap are approved before submit.
7. **Uncertain submit means reconcile.** Never blindly retry a generation that
   may already have been accepted and billed.
8. **Edit deliberately.** When a clip is mostly right, change one variable at
   a time instead of rerolling everything.

## 1. Intake

```yaml
project:
  title: ""
  goal: "explain | sell | announce | entertain | demonstrate | story"
  audience: ""
  platform: ""
  aspect_ratio: "16:9 | 9:16 | 1:1 | 4:5"
  target_duration_seconds: 0
  language_and_dialect: ""
  call_to_action: ""
assets:
  reference_images: []
  product_images: []
  character_references: []
  logo_file: ""
  brand_colors: []
  forbidden_elements: []
production:
  account_or_profile: ""
  project: ""
  preferred_model: ""
  clip_seconds: 0
  clip_count: 0
  credit_cap_per_clip: 0
  credit_cap_total: 0
  approval_owner: ""
```

Confirm what success looks like: viewer understanding, product recognition,
emotional beat, click, purchase, or story payoff. Do not start with camera
language before the communication goal is clear.

## 2. Mode selection

| Need | Mode | Notes |
|---|---|---|
| New scene from description | Text-to-video | Best for environments, concepts, simple action |
| Approved still must move | Image-to-video | Preserve composition; describe motion only |
| Same character/product across clips | Reference-to-video | Use approved references in every relevant clip |
| Several shots in one sequence | Multi-shot storyboard | Generate clips separately unless the tool proves continuity |
| Longer continuous action | Extend | Extend from a clean ending frame and simple motion |
| Fix one element | Edit/regenerate one clip | State what changes and what must stay fixed |
| Talking presenter series | Consistent talking character workflow | Use the dedicated character skill |

Ask these questions in order:

1. Is there an approved image that must be preserved?
2. Must a face, product, logo, or location stay identical?
3. Does the clip contain dialogue?
4. Is the action simple enough for one clip?
5. Does the story need cuts, or one continuous movement?
6. What is the riskiest element to prove in a sample?

## 3. Model routing

Choose the model by task risk, not habit:

- **Draft/pre-visualization:** faster or cheaper model for composition, action,
  and prompt semantics.
- **Character/dialogue:** model and mode that best preserve identity and native
  audio in the current tool surface.
- **Product detail:** reference-driven mode; avoid asking the model to invent
  labels, packaging text, or logo geometry.
- **Final hero shot:** highest approved quality only after the prompt is proven.
- **Extension:** use a clip with a stable final frame and uncomplicated motion.

Never silently downgrade or upgrade the model. If the approved model is busy,
limited, or unavailable, report the blocker, progress count, and options.

Do not publish or promise credit prices from memory. Read the current quote in
the tool when available and compare it with the approved cap before submit.

## 4. Storyboard and beat sheet

Plan the full sequence before generating:

| Clip | Seconds | Beat | Shot | Subject/action | Camera | Audio/dialogue | Continuity notes |
|---:|---:|---|---|---|---|---|---|
| 1 |  | Hook |  |  |  |  |  |
| 2 |  | Problem/context |  |  |  |  |  |
| 3 |  | Demonstration |  |  |  |  |  |
| 4 |  | Proof/detail |  |  |  |  |  |
| 5 |  | Payoff/CTA |  |  |  |  |  |

Storyboard rules:

- First clip earns attention without hiding the subject.
- Each clip changes one main thing: place, action, scale, emotion, or
  information.
- Close-ups prove detail; wide shots prove context.
- Dialogue clips need simpler camera and background action.
- Product clips need a clean hero frame before lifestyle movement.
- End on a frame that can hold the call to action or outro.

## 5. Continuity sheet

Create one sheet for the project and copy exact descriptors into every prompt:

```markdown
## Continuity Sheet
- Main character:
- Face/hair:
- Wardrobe:
- Product shape/material/colors:
- Location family:
- Time of day:
- Lighting:
- Color palette:
- Camera language:
- Lens feel:
- Audio voice/music:
- Logo treatment:
- Never changes:
- Never appears:
```

For a recurring character, add a verbatim identity block. For a product, add a
verbatim product block describing shape, material, color placement, cap/handle,
label area, and proportions. Do not ask the generator to redraw a logo from a
text description when an official logo file or product reference exists.

## 6. Prompt pack

Keep structured records, then submit clean prose.

### 6.1 JSON prompt schema

```json
{
  "project": "",
  "clip": 1,
  "version": 1,
  "mode": "text-to-video | image-to-video | reference-to-video | extend",
  "model": "",
  "aspect_ratio": "9:16",
  "duration_seconds": 8,
  "references": [
    {
      "file": "",
      "role": "identity | product | wardrobe | environment | style | start-frame"
    }
  ],
  "subject": "",
  "action": "",
  "environment": "",
  "camera": {
    "shot": "",
    "movement": "",
    "lens_feel": ""
  },
  "lighting": "",
  "style": "",
  "audio": {
    "dialogue_exact": "",
    "voice_direction": "",
    "sound_effects": "",
    "music": ""
  },
  "constraints": [
    "no watermark",
    "no generated logo",
    "no captions unless approved"
  ],
  "credit_cap": 0
}
```

### 6.2 Five-part prose formula

Build each prompt from five clear parts:

```text
[Camera: shot size, angle, movement, lens feel].
[Subject: exact identity/product block and action].
[Environment: place, time, background activity].
[Light and style: lighting, palette, realism level].
[Audio: exact dialogue in quotes, delivery, effects, music or silence].
[Constraints: what must not appear or change].
```

Example:

```text
Medium close-up, slow gentle push-in, natural 50mm feel. A ceramic irrigation
filter with a matte green cylindrical body and black ribbed cap stands on a
wooden bench while clear water begins flowing through a transparent outlet
tube. Bright greenhouse background, soft morning light, realistic product
photography, clean green and warm wood palette. Quiet water sound, no music,
no dialogue. Product shape and colors stay unchanged. No logo, no watermark,
no captions, no on-screen text.
```

### 6.3 Reference roles

Name the role of every reference image:

```text
Use image 1 as the identity anchor for the person. Use image 2 as the product
shape and color reference. Use image 3 only for environment and lighting.
Keep the face, product proportions, and label area consistent. Change only
the action and camera angle described below.
```

Ambiguous references cause identity, wardrobe, and background to blend. One
reference should have one primary job.

## 7. Workflow by video type

### 7.1 Explainer

- Start with the problem visible, not a title card.
- Show cause, mechanism, and result in separate beats.
- Use close-ups for the step the viewer must understand.
- Keep dialogue plain and sequential.
- End with one action the viewer can take.

### 7.2 Product video

- Lock product identity with references before lifestyle scenes.
- Hero shot first: clean background, correct proportions, readable silhouette.
- Demonstrate one benefit per clip.
- Hands must interact plausibly; inspect fingers, grip, reflections, and
  object deformation.
- Composite official logo and text in editing when accuracy matters.

### 7.3 Advertisement

- Hook in the first clip.
- One promise, one proof, one call to action.
- Avoid claims the user has not approved or cannot substantiate.
- Keep brand colors and logo treatment consistent.
- Produce platform-safe framing with space for captions and interface elements.

### 7.4 Story or new character

- Write a character sheet before scene prompts.
- Generate or approve reference stills before video.
- Keep wardrobe, hair, age presentation, and signature prop constant.
- Give each clip one emotional beat and one physical action.
- Use reaction shots sparingly; generated faces drift most in extreme emotion
  and fast movement.

### 7.5 Image-to-video

- Describe motion, camera, and audio; do not redescribe the whole image in a
  way that invites recomposition.
- State what must stay fixed: face, product, background, text, logo, lighting.
- Prefer subtle motion for portraits and product stills.
- If the start frame contains text or a logo, expect distortion and plan to
  composite accurate graphics in editing.

Template:

```text
Animate this image with [one motion]. Camera [movement]. Keep [identity,
product, background, lighting] unchanged. [Audio direction]. No new objects,
no new people, no watermark, no added text.
```

### 7.6 Multi-shot sequence

- Generate clips as separate controlled units unless the selected tool mode is
  proven to preserve continuity.
- Repeat continuity blocks verbatim.
- Match screen direction, time of day, wardrobe, and prop hand across cuts.
- Leave clean head and tail frames for editing.
- Review clips side by side before assembly.

### 7.7 Extend a clip

Extend only when:

- the final frame is stable;
- motion direction is simple;
- identity/product is still correct;
- dialogue does not need to continue across the seam;
- the extension prompt describes the next action, not a new scene.

Extension template:

```text
Continue from the final frame. [Subject] keeps [same motion] and then [one new
simple action]. Same location, lighting, wardrobe, product, and camera family.
No cut, no new person, no logo, no watermark, no added text.
```

If extension drifts, generate a new clip from an approved reference instead of
extending a flawed result.

## 8. Credit gates

Before any paid submit, record:

- account/profile and project;
- mode and model;
- clip number and version;
- references attached;
- quote when available;
- per-clip and total caps;
- expected output name and save location.

Sample the riskiest clip first. Do not batch-generate an unproven character,
product, dialogue line, or physics action.

If a submission outcome is uncertain, stop and reconcile project state before
retrying. A timeout, refresh, or missing tile is not proof that no charge
occurred.

Report limits and refusals immediately with done/remaining counts. Never switch
models, accounts, or projects silently to keep a batch moving.

## 9. QA

### 9.1 Frame pass

Inspect start, middle, and end frames for:

- identity/product consistency;
- hands and fingers;
- object shape and proportions;
- wardrobe and prop continuity;
- background people or forbidden elements;
- generated logo, watermark, captions, or garbled text;
- framing and platform safe zones.

### 9.2 Temporal pass

Watch the full clip for:

- melting, flicker, or morphing;
- objects appearing or disappearing;
- impossible physics;
- camera jumps;
- face or product drift;
- background instability;
- action completing too early or running past the clip.

### 9.3 Audio pass

Check:

- exact dialogue;
- dialect and pronunciation;
- voice consistency;
- lip movement plausibility;
- music/effects balance;
- no repeated words, cut-off ending, or long silence.

State clearly when audio judgment requires the user's listening verdict.

### 9.4 Repair strategy

Change one variable per retry:

| Defect | First repair |
|---|---|
| Face drift | Stronger reference role and verbatim identity block |
| Product deformation | Simpler motion, cleaner hero angle, product reference |
| Extra hands | Simpler grip/action, wider shot, fewer people |
| Garbled text | Remove generated text; composite in editing |
| Dialogue error | Shorten line, replace risky word, sample one clip |
| Chaotic background | Quieter location, fewer moving elements |
| Camera distraction | Locked-off or slower movement |

## 10. Assembly and delivery

- Order clips by storyboard, not generation time.
- Composite official logo, captions, and call-to-action graphics in editing.
- Normalize loudness and check music rights/approval.
- Verify duration, aspect ratio, resolution, audio, and playback.
- Keep project links, prompt pack, versions, and QA notes with the deliverable.
- Report clips used, rejected versions, defects, credits used when known, and
  decisions still awaiting the user.

## 11. Production record

```markdown
# [Project title]
- Goal:
- Platform/aspect:
- Mode/model:
- Credit cap:
- References:
- Continuity sheet:
- Approved script/storyboard version:

| Clip | Version | Mode | Status | File | QA notes | Credits |
|---:|---:|---|---|---|---|---:|
| 1 | 1 |  |  |  |  |  |
```

Resume from the record. Approval for a sample is not approval for a batch, and
approval for one video is not approval for a series.

## 12. Stop rules

Stop and report when:

- reference identity/product is missing or wrong;
- account/project/model differs from plan;
- quote exceeds cap;
- submission outcome is uncertain;
- usage limit or unusual-activity refusal appears;
- sample fails identity, product, dialogue, or physics QA;
- user says stop or pause.

## 13. Pre-generation checklist

- [ ] Goal and audience clear
- [ ] Mode selected
- [ ] Storyboard approved
- [ ] Continuity sheet locked
- [ ] Reference roles named
- [ ] Prompt pack recorded
- [ ] Riskiest clip sampled first
- [ ] Account/project/model confirmed
- [ ] Credit cap approved
- [ ] QA and assembly plan ready
