---
name: flow-storyboard
description: Plan Google Flow and Veo productions as storyboards, shot lists, continuity sheets, keyframes, start/end frames, and Scene Builder sequences. Use for multi-scene videos, ads, explainers, stories, recurring characters, product demonstrations, and any production where shots must connect visually, narratively, or temporally before credits are spent.
---

# Flow Storyboard

## Purpose

Turn a script or idea into a shootable sequence. A storyboard is a production contract: every shot has a purpose, a visual state, a transition, a continuity obligation, and a review gate.

Use this skill before generating multi-scene work. It prevents the common failure of beautiful isolated clips that do not cut together.

## Core principles

1. **Story before shots.** Know the hook, progression, proof, and payoff before listing scenes.
2. **Every shot earns its place.** If removing a shot changes nothing, remove it.
3. **Continuity is designed, not hoped for.** Track character, wardrobe, props, place, light, screen direction, and audio state.
4. **Keyframes before motion.** Approve the important still frames when identity or composition is risky.
5. **Transitions are shots too.** Decide how the viewer travels from one scene to the next.
6. **Sample the hardest shot first.** Test dialogue, hands, product handling, or transformation before easy establishing shots.
7. **Batch only after approval.** A storyboard is not permission to spend credits.
8. **Record versions.** A scene is not done because a file exists; it is done when it passes QA and is named in the record.

## Intake

```yaml
title: ""
goal: ""
audience: ""
platform: ""
aspect_ratio: "9:16"
target_duration_seconds: 60
clip_duration_seconds: 8
script_status: "idea | draft | approved"
character_or_product: ""
identity_assets: []
locations: []
must_show: []
must_never_show: []
dialogue_language: "ar-EG"
music_or_voice: ""
credit_ceiling_total: null
reviewer: ""
```

Calculate scene count from duration, then challenge it. A 60-second video does not automatically need eight equal scenes; it needs the right beats at the right lengths.

## Story structure

Use a simple beat map before the shot list:

| Beat | Job | Viewer question answered |
|---|---|---|
| Hook | Stop the scroll | Why should I care now? |
| Problem | Name the pain | Is this about me? |
| Shift | Introduce the idea/product/person | What changes? |
| Proof | Show evidence or demonstration | Why should I believe it? |
| Payoff | Deliver result or emotion | What do I gain? |
| Call to action | One next step | What do I do now? |

For stories, replace proof/CTA with escalation, climax, and resolution. For explainers, use question, mechanism, example, recap.

## Shot list template

| Scene | Time | Beat | Visual action | Shot/camera | Dialogue/audio | Continuity in | Continuity out | Mode | Risk |
|---:|---|---|---|---|---|---|---|---|---|
| 01 | 0–8s | Hook | Subject notices the problem | Wide waist-up, slow push-in | Verbatim line | Wardrobe A, prop in left hand | Subject looks right | Ingredients | Hands |
| 02 | 8–16s | Problem | Close view of failed result | Over-shoulder, static | Natural sound | Same room/light | Product centred | Image-to-video | Text |
| 03 | 16–24s | Shift | Subject presents solution | Medium shot, gentle pan | Verbatim line | Product in right hand | Smile to camera | Ingredients | Face |

Keep dialogue in the table verbatim. Do not paraphrase approved lines inside production documents.

## Scene card template

```yaml
scene: 1
purpose: "Hook"
duration_seconds: 8
location: ""
time_of_day: ""
characters: []
wardrobe: ""
props:
  - name: ""
    hand_or_position: ""
    state: ""
action_beginning: ""
action_middle: ""
action_end: ""
shot_size: "wide waist-up"
camera_movement: "slow push-in"
dialogue_verbatim: ""
audio: ""
reference_roles: []
mode: "text-to-video | image-to-video | frames | ingredients | extend"
model: ""
credit_ceiling: null
qa_focus: ["face", "hands", "prop", "pronunciation"]
status: "planned | approved | sampled | generated | qa-pass | qa-fail | final"
```

## Continuity sheet

Track state across scenes:

| Element | Scene 1 | Scene 2 | Scene 3 | Rule |
|---|---|---|---|---|
| Character face/hair | Reference A | Same | Same | Never regenerate identity from text alone |
| Wardrobe | Navy shirt | Navy shirt | Navy shirt | No colour drift |
| Prop | Phone in left hand | Phone on table | Phone in left hand | State every change |
| Location | Workshop | Same bench | Same bench | Background layout fixed |
| Light | Window left | Window left | Window left | No time jump |
| Screen direction | Looks right | Looks right | To camera | Preserve eyeline logic |
| Audio | Room tone | Room tone | Room tone | Voice identity fixed |

Continuity categories:

- **Identity:** face, hair, age, body type, voice.
- **Wardrobe:** colour, logos, accessories, sleeves, footwear.
- **Props:** hand, position, open/closed, full/empty, damage, label direction.
- **Place:** furniture, windows, background objects, signage.
- **Light:** direction, colour temperature, shadows, time of day.
- **Camera:** axis, eyeline, movement direction, shot scale progression.
- **Audio:** voice, ambience, music level, dialogue pace.
- **Graphics:** logo position, captions, lower thirds, end card.

## Keyframes

Create or select keyframes when:

- A recurring character must stay identical.
- A product shape or label must remain exact.
- A transformation needs controlled start and end states.
- Several scenes share one location.
- The client must approve composition before motion.
- A failed clip needs a clearer visual target.

Keyframe set:

1. **Establishing keyframe:** place, subject scale, light.
2. **Identity keyframe:** face, wardrobe, posture.
3. **Action keyframe:** peak gesture or product moment.
4. **Ending keyframe:** final expression/composition for transition.
5. **Insert keyframe:** product, screen, hands, or detail close-up.

Label what each keyframe controls. A beautiful reference with no assigned job creates ambiguity.

## Start/end frames

Use start/end frames for:

- Before/after reveals.
- Product opening, closing, assembling, or transforming.
- Character entering or exiting a composition.
- Camera moves that must land on an exact final frame.
- Matching the end of one scene to the start of the next.

Template:

```yaml
scene: 4
start_frame:
  file: "scene-04-start.png"
  controls: "Closed box centred on table, hands at frame edges"
end_frame:
  file: "scene-04-end.png"
  controls: "Open box, product upright, subject smiling behind it"
motion_between: "Hands open the lid slowly; product rises into view; no camera cut"
must_not_change: ["box colour", "table", "background", "wardrobe"]
risk: "Fingers during lid movement"
sample_first: true
```

Avoid asking start/end frames to perform impossible morphs. If the states are too different, add an intermediate shot or accept a cut.

## Scene Builder sequence

When using a scene-building workflow:

1. Create one scene per beat, not one scene per sentence.
2. Name scenes by number and purpose: `01-hook`, `02-problem`, `03-proof`.
3. Attach identity references consistently.
4. Generate the highest-risk scene as the sample.
5. Review motion and audio before extending or chaining.
6. Use extension only when the previous clip's final state is correct.
7. Keep rejected versions out of the final sequence.
8. Export or record each approved clip separately before assembly.

Extension rule: extending a flawed clip multiplies the flaw. Fix identity, hands, prop state, and pronunciation before continuing.

## Shot grammar

Choose shot size by information need:

| Shot | Use for | Watch out |
|---|---|---|
| Extreme wide | Place, scale, isolation | Subject may become unreadable on phone |
| Wide full body | Movement, environment, group | Face identity weaker |
| Wide waist-up | Talking character, gesture, prop | Hands must stay in frame |
| Medium close-up | Emotion, dialogue, product beside face | Face may fill frame if camera pushes too far |
| Close-up | Reaction, detail, texture | Identity and hand errors become obvious |
| Insert | Product, screen, hands, evidence | Text/label distortion |
| Over-shoulder | Point of view, demonstration | Extra person ambiguity |
| Top-down | Process, food, desk, assembly | Hands and shadows |

Camera movement must have a reason:

- **Push-in:** importance, intimacy, reveal.
- **Pull-back:** context, consequence, ending.
- **Pan:** follow attention or reveal space.
- **Tracking:** journey, energy, process.
- **Static:** performance, dialogue, product clarity.
- **Handheld:** urgency, realism, documentary feel.
- **Orbit:** product form, hero moment; use sparingly with people.

## Arabic dialogue storyboard example

| Scene | Beat | Visual | Dialogue verbatim |
|---:|---|---|---|
| 01 | Hook | شخصية ثابتة تنظر للكاميرا وتمسك المنتج | "لو كل مرة بتضيع وقتك في نفس المشكلة، اسمعني للآخر" |
| 02 | Problem | لقطة قريبة للمشكلة من غير نص مولد | "المشكلة مش فيك، المشكلة إن الطريقة القديمة بطيئة" |
| 03 | Proof | تجربة عملية واضحة بإيدين ظاهرتين | "بص الفرق بنفسك، خطوة واحدة والنتيجة بانت" |
| 04 | Payoff | ابتسامة ونتيجة نهائية في الكادر | "كده الشغل يخلص أسرع، ومن غير تعقيد" |

Check each line against clip duration with Arabic QA before generation. A storyboard cannot rescue an unspeakable line.

## Production order

Do not generate strictly from scene 1 when risk is uneven:

1. Hardest dialogue/identity scene.
2. Product/hand interaction scene.
3. Transformation or start/end-frame scene.
4. Remaining dialogue scenes.
5. Establishing and insert shots.
6. End card or CTA visual.

This order reveals systemic problems while the credit spend is still small.

## Review gates

### Gate A: Storyboard approval

- [ ] Beat map approved
- [ ] Scene count and durations approved
- [ ] Dialogue verbatim approved
- [ ] Identity and brand rules attached
- [ ] Credit ceiling stated

### Gate B: Keyframe approval

- [ ] Character/product identity correct
- [ ] Composition readable at phone size
- [ ] Wardrobe, props, and place correct
- [ ] No invented logo or text

### Gate C: Sample approval

- [ ] Face and voice match
- [ ] Hands and props pass
- [ ] Motion completes inside duration
- [ ] Pronunciation passes
- [ ] Camera endpoint correct

### Gate D: Batch approval

- [ ] Sample approved by named reviewer
- [ ] Remaining scenes listed
- [ ] Per-scene and total credit ceilings set
- [ ] Failure/repair limit agreed

### Gate E: Assembly approval

- [ ] Only QA-pass clips included
- [ ] Order, captions, logo, music, and end card checked
- [ ] Final duration and aspect ratio verified
- [ ] File names and delivery folder recorded

## Assembly plan

```yaml
intro:
  file: ""
  duration_seconds: 0
scenes:
  - file: "scene-01-v2.mp4"
    trim_in: "0.0s"
    trim_out: "8.0s"
    transition_out: "cut"
logo_overlay:
  asset: "official-transparent-logo.png"
  position: "top"
  applies_to: "scenes only"
captions:
  language: "ar-EG"
  source: "approved dialogue"
music:
  level_under_dialogue: "low"
outro:
  file: ""
  duration_seconds: 0
export:
  aspect_ratio: "9:16"
  resolution: ""
  filename: ""
```

Never generate a logo inside scenes when an official transparent asset can be composited. Keep intro/outro assets unchanged when the production system provides saved versions.

## Naming

Use stable names:

```text
project-scene-01-hook-v1.mp4
project-scene-01-hook-v2-approved.mp4
project-scene-02-problem-v1.mp4
project-keyframe-character-front.png
project-final-9x16-v1.mp4
```

Never overwrite an approved version. A new attempt gets a new version number.

## Common storyboard failures

- **Talking-head monotony:** Add inserts, demonstrations, reaction shots, or environment beats.
- **Jumping wardrobe/props:** Continuity sheet was missing or ignored.
- **Dialogue scenes with no visual change:** Give the speaker a task, prop, movement, or reveal.
- **Too many locations:** Each new place costs identity and continuity control.
- **CTA without proof:** Viewer is asked to act before believing.
- **Extension chain drift:** Long chains accumulate face, light, and prop errors.
- **Keyframe mismatch:** Approved still and generated motion use different identity references.
- **Batch before sample:** The same defect is purchased many times.

## Delivery

Deliver the storyboard as:

1. Beat map.
2. Shot list table.
3. Continuity sheet.
4. Keyframe/start-end-frame plan.
5. Production order by risk.
6. Credit ceilings and review gates.
7. Assembly and naming plan.

State clearly what is approved, what is assumed, and what still needs the reviewer's decision.
