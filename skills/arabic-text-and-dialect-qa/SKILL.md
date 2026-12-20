---
name: arabic-text-and-dialect-qa
description: Check Arabic in-image text and spoken Arabic dialogue for Google Flow, Veo, and Nano Banana productions, with special depth for Egyptian/Cairene speech. Use before approving scripts, headlines, posters, social designs, captions, character dialogue, voice generation, or any generated Arabic that must be spelled, pronounced, and understood exactly.
---

# Arabic Text and Dialect QA

## Purpose

Protect Arabic from the two failures generators make most: distorted written text and unnatural or mispronounced speech. This skill checks spelling, letterforms, word choice, dialect, rhythm, risky words, and delivery before credits are spent and after media is generated.

Arabic QA is not copyediting for formal correctness alone. The standard is: **the intended audience reads it instantly and hears it as natural speech.**

## Two separate checks

### Written Arabic QA

For headlines, posters, packaging, signs, captions, thumbnails, and social designs:

- Exact spelling and punctuation.
- Correct letter connections and isolated/final forms.
- Hamza, ta marbuta, alif maksura, and diacritics when they matter.
- Reading order and line breaks.
- Font legibility at final size.
- No invented words, extra letters, mirrored text, or pseudo-Arabic.
- Logo, footer, phone, and website copied from official assets/data.

### Spoken Arabic QA

For dialogue, voice-over, character speech, and narration:

- Dialect authenticity.
- Natural word order and rhythm.
- Speakability inside clip duration.
- Pronunciation risk by word.
- Ambiguous words that a voice model may read formally or incorrectly.
- Brand names and technical terms spoken as the audience says them.
- No stage directions inside the spoken line.

Never approve written text by listening to it, and never approve dialogue only by reading it silently. Read dialogue aloud at performance pace.

## Intake

```yaml
content_type: "in-image text | dialogue | caption | mixed"
dialect: "Cairene Egyptian"
audience: ""
verbatim_text: ""
brand_names: []
technical_terms: []
clip_duration_seconds: 8
voice: "saved voice | new voice | narration"
must_keep_words: []
forbidden_words: []
final_size: "1080x1350"
reviewer: ""
```

Preserve the user's approved wording as the source of truth. Suggest replacements; do not silently rewrite meaning, claims, prices, names, or calls to action.

## Cairene dialogue rules

Use spoken Cairene when the audience is Egyptian and the character should sound natural:

- Prefer everyday verbs and connectors over formal written equivalents.
- Keep sentence rhythm conversational; short clauses travel better in short clips.
- Use one flowing thought per scene when pauses break performance.
- Avoid stacking formal nouns, passive constructions, and abstract claims.
- Write brand names in Arabic inside dialogue when Latin spelling may be read letter by letter or with the wrong accent.
- Test numbers, percentages, dates, and units aloud; spoken form may differ from written form.
- Avoid tongue-twisters, repeated similar sounds, and dense consonant clusters.

### Formal to spoken examples

| Formal / stiff | Natural Cairene direction |
|---|---|
| "سوف نقوم بمساعدتك في حل المشكلة" | "هنساعدك تحل المشكلة" |
| "يتميز هذا المنتج بالجودة العالية" | "المنتج ده جودته عالية" |
| "قم بالضغط على الزر التالي" | "دوس على الزرار اللي جاي" |
| "للحصول على أفضل النتائج" | "عشان تاخد أحسن نتيجة" |
| "لا تتردد في التواصل معنا" | "كلمنا على طول" |

These are direction examples, not automatic replacements. Preserve the client's voice and claim.

## Word-check process

Check every content word in a dialogue line:

1. **Meaning:** Is this the word a Cairene speaker would choose?
2. **Pronunciation:** Could the model read it formally, split it, or stress the wrong syllable?
3. **Ambiguity:** Does the spelling allow another common reading?
4. **Length:** Does the word slow the line or create a consonant pile-up?
5. **Brand safety:** Is the name pronounced as approved?
6. **Replacement:** Is there a simpler spoken synonym with the same meaning?

Create a risky-word list per production. Once a word fails in the saved voice, ban it for that voice until a controlled sample proves otherwise.

### Risky-word table

| Word / phrase | Risk | Safer spoken alternative | Status |
|---|---|---|---|
| "حاسبة" | May be heard as a different form in some voices | "برنامج حساب" | Test or ban per voice |
| Latin brand spelling | Letter-by-letter or foreign stress | Arabic phonetic spelling | Preferred in dialogue |
| Long technical compound | Rushed or swallowed syllables | Short explanation in plain words | Split scene if needed |
| Formal passive phrase | Sounds written, not spoken | Active Cairene verb | Rewrite |
| Number + unit cluster | Wrong grouping or pace | Speak the full phrase naturally | Read aloud |

Do not universalise one voice's failure to every voice. Record the voice, model, date, and exact failure.

## Tashkeel and spelling aids

Diacritics can help a human reader but do not guarantee model pronunciation. Use them selectively:

- Add tashkeel only to the ambiguous word, not the whole line, unless the production has tested full tashkeel.
- Test the exact spelling that will be submitted; do not approve one version and generate another.
- If tashkeel makes delivery robotic or changes stress, remove it and replace the word.
- Arabic phonetic spelling of a brand is a pronunciation instruction; keep the official Latin spelling in captions, logo, and footer.

Example direction:

```text
Dialogue verbatim: "مع أجرو ويزدوم هتعرف تزرع صح من أول مرة"
Caption/footer: official brand spelling and logo from approved assets
```

## Duration and rhythm check

Read the line aloud with a timer at natural performance pace:

- If it only fits when rushed, it does not fit.
- If the speaker must pause unnaturally between clauses, split or shorten.
- Leave room for facial expression, gesture, and the final word to land.
- One idea per short clip beats three compressed claims.
- Names, numbers, and calls to action need extra clarity time.

Record:

```yaml
line: ""
target_seconds: 8
read_aloud_seconds: 7.2
pace: "natural | tight | rushed"
breath_points: []
decision: "approve | shorten | split | replace risky word"
```

## In-image Arabic text rules

Generated Arabic text is high risk. Decide early:

| Situation | Safer method |
|---|---|
| Short headline, large type | Generate with exact text, then inspect letter by letter |
| Long headline or several lines | Generate text-free scene, composite typography later |
| Logo, footer, phone, website | Always composite official assets/data later |
| Packaging label | Use approved product image/reference; do not invent label text |
| Caption/subtitle | Add in editing from approved dialogue |
| Decorative sign in background | Avoid readable text unless it is story-critical |

### Exact-text prompt pattern

```text
Exact Arabic headline, spelled character for character, large and legible:
"ازرع صح من أول مرة"
No other words, no invented letters, no Latin text, no logo.
Leave clean space at the bottom for an official footer added later.
```

Keep the headline short. Every extra line multiplies letterform and line-order risk.

## Letter-by-letter inspection

Inspect generated Arabic at 100% zoom and at phone size:

- [ ] Every word matches the approved text.
- [ ] No missing, duplicated, or swapped letters.
- [ ] Hamza and dots are present and correctly placed.
- [ ] Ta marbuta and ha are not confused.
- [ ] Alif maksura and ya are correct.
- [ ] Letters connect where they should and break where they should.
- [ ] Line order reads correctly right to left.
- [ ] Punctuation sits in the correct visual position.
- [ ] Numbers and Latin fragments do not reverse the phrase.
- [ ] Text is not mirrored, stretched, or partially hidden.
- [ ] Headline remains legible in the platform crop and safe zone.

Compare against the approved string visually, not from memory. Mark each word pass/fail.

## Mixed Arabic, numbers, and Latin

Mixed-direction text needs special care:

- Keep phone numbers, websites, prices, and handles in official footer assets when possible.
- Check that numbers did not reverse or attach to the wrong word.
- Check percent signs, currency, and units in final rendered order.
- Do not let a generator invent a website, handle, or phone digit.
- In dialogue, write the spoken form; in captions, use the approved written form.

Example:

```yaml
dialogue: "الخصم عشرين في المية لحد آخر الأسبوع"
caption: "خصم 20% حتى نهاية الأسبوع"
footer: "official website and phone composited later"
```

## Pronunciation QA after generation

Listen without reading the script first:

1. Transcribe what you actually hear.
2. Compare it with the approved line word by word.
3. Mark swallowed, substituted, or mis-stressed words.
4. Check brand name, numbers, and call to action separately.
5. Check pace, pauses, emotion, and voice identity.
6. Decide: pass, repair prompt, replace word, split scene, or regenerate sample.

### Listening sheet

| Scene | Approved line | Heard line | Error type | Decision |
|---|---|---|---|---|
| 01 | "هنبدأ من أول خطوة" | "هنبدأ من أول خطوة" | None | Pass |
| 02 | "برنامج حساب بسيط" | "برنامج حساب بسيط" | None | Pass |

Error types: substitution, omission, addition, stress, dialect drift, pace, pause, voice drift, unclear brand.

## QA score

Score each item before batch approval:

| Criterion | Points |
|---|---:|
| Meaning and claim preserved | 20 |
| Dialect naturalness | 20 |
| Pronunciation clarity | 20 |
| Rhythm and duration fit | 15 |
| Brand/number accuracy | 15 |
| Written spelling/letterforms, when applicable | 10 |
| **Total** | **100** |

Decision bands:

- **90–100:** Approve.
- **80–89:** Approve only with named minor risk and reviewer acceptance.
- **65–79:** Repair wording or regenerate sample.
- **Below 65:** Stop; rewrite or change production method.

A single wrong brand name, phone digit, price, or claim is an automatic fail regardless of total score.

## Repair strategies

- **Mispronounced word:** Replace with a spoken synonym; do not keep retrying the same spelling.
- **Formal delivery:** Rewrite in Cairene word order and verbs.
- **Rushed line:** Shorten or split; never direct the voice to speak unnaturally fast.
- **Robotic pauses:** Join clauses into one flowing thought and remove punctuation that invites stops.
- **Brand misread:** Use Arabic phonetic spelling in dialogue; keep official spelling visually.
- **Distorted headline:** Shorten text, enlarge type, or composite typography after generation.
- **Footer errors:** Remove footer from generation; composite official footer.
- **Caption mismatch:** Rebuild captions from approved dialogue, not from automatic transcription alone.

## Approval record

```yaml
item: "scene-01 / post-01"
verbatim_approved: ""
dialect: "Cairene Egyptian"
read_aloud_seconds: 7.4
risky_words_checked: []
replacements_approved: []
written_text_checked_letter_by_letter: true
qa_score: 94
automatic_fail: false
reviewer: ""
decision: "approve | repair | reject"
notes: ""
```

## Delivery

Deliver:

1. The exact approved Arabic text/dialogue.
2. Risky words and replacements with reasons.
3. Read-aloud duration and pace decision.
4. Written-text method: generated, composited, or hybrid.
5. QA score and automatic-fail check.
6. What must be listened to or inspected in the sample.

Never claim Arabic is correct because it looks plausible. It passes only after letter-by-letter reading or unaided listening, according to its medium.
