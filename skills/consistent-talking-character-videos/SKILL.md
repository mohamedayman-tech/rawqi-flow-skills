---
name: consistent-talking-character-videos
description: Produce short talking-character videos in Google Flow/Veo with a saved character and saved voice, approved dialect dialogue, sequential scenes, sample-first generation, pronunciation and movement QA, credit gates, and clean assembly. Use for recurring presenter, expert, mascot, or brand-character videos where identity and voice must stay consistent across scenes and episodes.
---

# Consistent Talking Character Videos

Use this skill when the same character must speak across several generated clips
without drifting in face, body, wardrobe, voice, dialect, or delivery. It is a
production discipline, not a prompt trick: lock identity first, approve the
script before spending credits, prove one sample, then generate the rest.

Write production prompts in detailed English. Keep spoken dialogue and any
required on-screen text in the exact language and spelling approved by the
user. Do not translate dialogue inside the prompt unless the user asks for a
translation.

## Non-negotiable rules

1. **Script before generation.** Show the full spoken script and scene split.
   Generate only after approval.
2. **Saved character, saved voice.** Reuse the existing character entity and
   the voice attached to it. Never audition, replace, or silently recreate a
   voice for an established series.
3. **One continuous talk.** Scenes are chapters of one speech, not separate
   advertisements. No scene repeats words another scene already said.
4. **Sample first.** After a script, dialect, character, or voice change,
   generate one sample scene and wait for a listening verdict before a batch.
5. **No generated logo.** Keep logos, watermarks, captions, and brand marks
   out of generated scenes. Composite the official transparent logo during
   editing.
6. **Credit gate before every paid submit.** State the model, scene count,
   expected quote when available, and the approved cap. Never raise the cap
   silently.
7. **Uncertain submit means stop.** If a submission may have been accepted but
   the result is unclear, reconcile the project state before any retry. Never
   blindly resubmit a possibly billed generation.
8. **Report blockers immediately.** Usage limits, refusals, missing character
   or voice, wrong account/project, and model changes stop the batch and are
   reported with exact progress counts.

## 1. Intake

Collect or confirm these fields before writing prompts:

```yaml
series:
  title: ""
  audience: ""
  language_and_dialect: ""
  platform: ""
  aspect_ratio: "16:9 | 9:16 | 1:1"
  target_duration_seconds: 0
  intro_seconds: 0
  outro_seconds: 0
  clip_seconds: 0
  scene_count: 0
character:
  saved_entity_name: ""
  saved_entity_id: ""
  reference_images: []
  saved_voice_name: ""
  wardrobe: ""
  signature_props: []
production:
  account_or_profile: ""
  project: ""
  model: ""
  credit_cap_per_scene: 0
  credit_cap_total: 0
  approval_owner: ""
```

Do the timing arithmetic out loud:

```text
intro + (scene_count × clip_seconds) + outro = total duration
```

If the arithmetic does not match the requested duration, fix the scene count
or clip length before writing dialogue.

## 2. Lock identity before spending

### 2.1 Identity ladder

Prefer the strongest available identity anchor, in this order:

1. Existing saved character entity with its saved voice.
2. Existing saved character entity plus approved reference images.
3. Approved reference images used as ingredients/references in every scene.
4. A written character sheet repeated verbatim in every prompt.

Do not move down the ladder silently. If the saved entity or voice is not
visible in the intended project, stop and report that exact state. Recreating
a character is a separate approved task because face and voice can drift.

### 2.2 Character sheet

Create one sheet and reuse it without paraphrasing:

```markdown
## Character Sheet — [Name]
- Age presentation:
- Face:
- Hair:
- Skin tone:
- Build:
- Wardrobe:
- Shoes/accessories:
- Signature prop:
- Voice:
- Speech pace:
- Emotional register:
- Never changes:
- Never appears:
```

### 2.3 Verbatim identity block

Turn the sheet into one compact English block. Paste it word for word into
every scene prompt for that character.

```text
[Name], [age presentation], [face and hair], [build], wearing [exact wardrobe],
[signature prop and how it is held], calm confident expression, natural skin
texture, realistic human proportions, exactly two hands.
```

Changing even small identity words between scenes invites drift. Scene-specific
text may change location, action, camera, and dialogue; identity text may not.

### 2.4 Wardrobe and props

- Keep wardrobe constant inside one video unless the script explicitly needs
  a change.
- Name the hand holding a prop, its size, and its position.
- Keep handheld props small, low, and visible for the whole clip when they are
  part of the identity.
- A prop must never cover the face, float, duplicate, or disappear mid-scene.
- State `exactly two hands` and inspect for extra, fused, or missing fingers.

## 3. Script first

### 3.1 Approval gate

Present:

- total duration arithmetic;
- one line per scene;
- estimated speaking time per line;
- location and shot idea per scene;
- words flagged for pronunciation risk;
- model, scene count, and credit cap.

Wait for approval before generation.

### 3.2 One flowing sentence per scene

Write each scene as one flowing conversational sentence when the clip is short.
Avoid internal full stops, list-like fragments, and breath pauses that make the
model stop and restart. The line should fill the clip at a natural pace with
no silent tail and no rushed ending.

Good scene line shape:

```text
[Hook or problem] + [clear explanation] + [one practical next step]
```

Keep one idea per scene. If a line needs two ideas, split the scene or move one
idea to the next clip.

### 3.3 Dialect lock

Write dialogue in the spoken words of the approved dialect, not in formal
written language. Read every line aloud as ordinary conversation. Rewrite:

- formal connectors that nobody says in that dialect;
- newsreader or advertising constructions;
- terms the dialect pronounces differently;
- ambiguous words that can be read two ways;
- brand names written in a script that changes pronunciation.

Spell names and brand words inside dialogue the way the approved dialect says
them. Example pattern:

```text
Dialogue (exact): «...»
Delivery: natural spoken Cairene Arabic, warm and confident, continuous
conversational pace, no formal Arabic, no pauses between clauses.
```

### 3.4 Cairene Arabic dialogue notes

Use this subsection when the approved dialect is Egyptian/Cairene Arabic:

- Prefer everyday spoken forms over formal equivalents.
- Keep the sentence moving like one breath of conversation.
- Write brand names in Arabic spelling that produces the intended sound.
- Replace a word the model mispronounces once with an unambiguous spoken
  phrase. Do not keep retrying the same word with vowel marks or spelling
  guides after a proven misreading.
- Record banned words and approved replacements in the production record.
- Check every remaining script in the series for banned words before the next
  generation.

Example only:

```text
«لو الورق بدأ يصفر من تحت، ما تستناش لحد ما المشكلة تكبر، صوّر النبات وابعت الصورة وهنقولك تبدأ منين.»
```

### 3.5 Word check

Before approval, mark risky words:

| Risk | Fix |
|---|---|
| Two possible readings | Replace with an unambiguous noun phrase |
| Formal word in dialect dialogue | Replace with the spoken form |
| Brand name in foreign script | Spell it for the approved pronunciation |
| Long technical term | Shorten or explain in plain words |
| Word misread in a previous scene | Ban it and use the approved replacement |

## 4. Beat sheet

Plan the whole video before generating scene one:

| Scene | Seconds | Spoken line | Location | Shot | Movement | Prop | Purpose |
|---:|---:|---|---|---|---|---|---|
| 1 | 8 |  |  | Wide waist-up |  |  | Hook/problem |
| 2 | 8 |  |  | Wide waist-up |  |  | Explanation |
| 3 | 8 |  |  | Wide waist-up |  |  | Practical step |
| 4 | 8 |  |  | Wide waist-up |  |  | Proof/detail |
| 5 | 8 |  |  | Wide waist-up |  |  | Objection answer |
| 6 | 8 |  |  | Wide waist-up |  |  | Offer/next step |
| 7 | 8 |  |  | Wide waist-up |  |  | Closing call |

Adapt the row count to the approved duration. Vary location and background to
fit the line, but keep identity, wardrobe, voice, framing family, and light
quality consistent.

Default framing for a talking presenter:

- wide waist-up shot;
- character alone in frame;
- face never filling the frame;
- enough environment visible to understand the place;
- gentle camera movement only when it does not distract from speech;
- no second person in foreground or background unless the script requires one
  and the user approved it.

## 5. Prompt pack

Keep a structured record for every scene, then submit clean prose to the
generator.

### 5.1 JSON prompt schema

```json
{
  "series": "",
  "video_id": "",
  "scene": 1,
  "version": 1,
  "aspect_ratio": "16:9",
  "duration_seconds": 8,
  "model": "",
  "character": {
    "entity_name": "",
    "entity_id": "",
    "identity_block": "",
    "voice": "saved voice attached to the character"
  },
  "scene": {
    "location": "",
    "time_of_day": "",
    "shot": "wide waist-up",
    "camera_movement": "slow gentle push-in",
    "action": "",
    "prop": {
      "name": "",
      "hand": "left",
      "position": "small, low by the side, visible throughout"
    }
  },
  "dialogue": {
    "language": "Egyptian Arabic (Cairene)",
    "exact_text": "",
    "delivery": "one flowing conversational sentence, natural pace, no pauses"
  },
  "constraints": [
    "exactly two hands",
    "character alone in frame",
    "no logo",
    "no watermark",
    "no captions",
    "no on-screen text"
  ],
  "credit_cap": 0
}
```

### 5.2 Prose prompt template

```text
[Verbatim identity block]. Wide waist-up shot in [location], [time/light].
The character [simple action connected to the line], [prop rule], looking
naturally toward camera while speaking. Gentle [camera movement], realistic
human movement, natural skin texture, clean composition with space around the
character. The character says in [dialect], exactly: "[approved dialogue]"
Delivery: [pace, tone, continuous sentence, no pauses]. Exactly two hands.
Character alone in frame. No logo, no watermark, no captions, no on-screen
text.
```

Do not add a second speaker, background crowd, dramatic action, or cinematic
excess unless the approved script requires it. Talking-character quality comes
from clarity and continuity, not spectacle.

## 6. Generation gates and credit safety

### 6.1 Before any paid generation

Confirm and record:

- correct account/profile and project;
- saved character entity visible;
- saved voice attached;
- approved script version;
- model and aspect ratio;
- scene number and version;
- quote when available;
- per-scene and total credit caps;
- output naming and save location.

If any item is missing or different, stop before submit.

### 6.2 Sample gate

Generate one sample scene first when any of these changed:

- character or reference image;
- voice;
- dialect or script style;
- model;
- framing or prop rule;
- account, project, or generation tool.

Send the sample with a clear label: series, video, scene, version. Wait for the
user's listening verdict on pronunciation and delivery before generating the
rest.

### 6.3 Batch gate

After sample approval, generate in the batch size the user approved. Name every
scene by video and scene number from the first generation. Report progress as
counts the user can check: done, remaining, current scene, failures, credits
used when known.

### 6.4 Uncertain submissions

If the interface, API, or network leaves doubt about whether a paid generation
was accepted:

1. Stop submitting new scenes.
2. Refresh/read the project state.
3. Look for the new media item, job, or charge record.
4. Report the exact uncertain state.
5. Retry only after reconciliation proves the first submit did not create a
   billed result, or after the user explicitly approves another paid attempt.

Never treat a timeout as proof that nothing was billed.

## 7. QA gates

Do not present a scene as clean until it passes the checks you can actually
perform. Say plainly when pronunciation judgment belongs to the user's ear.

### 7.1 Frame pass

Inspect start, middle, and end frames:

- same face and hair;
- same wardrobe;
- exactly two hands;
- fingers plausible;
- prop in the named hand;
- prop visible and correctly sized;
- character alone;
- framing wide enough;
- no logo, watermark, captions, or stray text;
- background does not contain a forbidden person or object.

### 7.2 Temporal pass

Watch the whole clip:

- hands do not multiply, merge, or pass through objects;
- prop does not disappear, jump hands, or change size;
- face does not melt or drift;
- mouth movement matches speech rhythm;
- camera movement does not crop the head or prop out;
- background stays stable;
- no sudden wardrobe or location change.

### 7.3 Audio pass

Listen when audio access is available; otherwise ask for the user's verdict:

- exact approved words;
- correct dialect;
- brand name pronounced correctly;
- one flowing sentence with no unnatural stops;
- speech fills the clip;
- no repeated phrase;
- no silent tail;
- voice matches the saved voice;
- volume and pace match neighboring scenes.

### 7.4 Reject and repair

Reject a scene for identity drift, wrong voice, wrong dialect, extra hands,
missing prop, second person, generated logo/text, cut-off speech, or long
silence. Repair by changing one variable at a time: line wording, shot,
location, action, or prop rule. Do not change identity block and script and
model in the same retry unless the user approves a reset.

## 8. Assembly

- Use saved intro and outro files exactly as approved; do not rebuild them
  silently.
- Composite the official transparent logo during editing, in the approved
  position and size, over scenes only unless the brand rule says otherwise.
- Keep scene order and naming traceable to the beat sheet.
- Normalize loudness across scenes without changing voice character.
- Check total duration, aspect ratio, resolution, audio presence, and file
  playback before delivery.
- Deliver the merged file plus a short report: scenes used, versions, defects
  found, credits used when known, and items awaiting user judgment.

## 9. Batch, resume, and records

Keep a production record per video:

```markdown
# [Series] — [Video title]
- Script version:
- Character entity:
- Saved voice:
- Model:
- Credit cap:
- Intro/outro files:
- Logo file:
- Banned words and replacements:

| Scene | Version | Status | File | QA notes | Credits |
|---:|---:|---|---|---|---:|
| 1 | 1 | approved |  |  |  |
```

Resume from the record, not from memory. Permission for one scene is not
permission for the whole series. A pause order stops generation immediately;
when resuming, restate which video, scene, and version are on the table.

## 10. Stop rules

Stop and report before spending more credits when:

- character entity or saved voice is missing;
- account/project/model differs from the approved plan;
- quote exceeds the cap or cannot be read when a cap is required;
- submission outcome is uncertain;
- usage limit or unusual-activity refusal appears;
- sample pronunciation is rejected;
- identity drifts in two consecutive attempts;
- the user says stop or pause.

## 11. Pre-generation checklist

- [ ] Script approved
- [ ] Timing arithmetic confirmed
- [ ] Character sheet locked
- [ ] Verbatim identity block unchanged
- [ ] Saved voice confirmed
- [ ] Dialect and banned-word check done
- [ ] Beat sheet complete
- [ ] Prompt pack recorded
- [ ] Account/project/model confirmed
- [ ] Credit cap approved
- [ ] Sample gate planned
- [ ] QA and assembly rules ready
