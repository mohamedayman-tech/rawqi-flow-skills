# Troubleshooting

## حل المشاكل

Diagnose before regenerating. Every retry should change one identified variable; otherwise credits buy the same defect again.

## First response checklist

1. Save the failed output and its prompt, mode, model, references, and credit cost.
2. Name the defect precisely: identity, hands, motion, dialogue, text, logo, composition, or continuity.
3. Decide whether the fix belongs in script, reference, prompt, mode, model, or editing.
4. Generate one corrected sample.
5. Compare against the approved reference, not against hope.

## Face changes between scenes

Likely causes: text-only generation, weak references, changing wardrobe/lighting descriptions, close-ups from different angles, or recreating a saved character.

Fixes:

- Move to Ingredients, Frames, or the saved Character workflow.
- Reuse the character block verbatim.
- Lock wardrobe, hairstyle, age range, and facial hair.
- Keep shot size and camera height consistent for dialogue scenes.
- Approve a reference sheet before the batch.

Do not accept "close enough" for a recurring presenter. Small drift compounds across episodes.

## Extra hands, fingers, or limbs

Likely causes: complex gestures, hands crossing the body, holding small objects, multiple people, or motion that hides and reveals hands.

Fixes:

- Simplify the action; one gesture per clip.
- Keep hands visible and separated.
- Use a wider shot.
- Put the prop in one named hand and keep it there.
- Avoid hand-to-face contact, counting on fingers, typing, and intricate tool use unless essential.
- State exactly two hands, but also design the shot so two hands are easy.

If the hands fail twice with the same action, redesign the action instead of repeating the prompt.

## Prop disappears or changes hand

Fixes:

- Name the prop, its size, colour, and which hand holds it.
- Keep the prop visible for the whole clip.
- Avoid turns that hide the prop behind the body.
- Use a start frame where the prop is already correct.
- Check the first, middle, and last seconds, not only the thumbnail.

## Dialogue pronunciation is wrong

Likely causes: formal written language, ambiguous spelling, long lines, brand names, numbers, or words the model consistently misreads.

Fixes:

- Rewrite in spoken dialect.
- Shorten the line; one flowing sentence per short clip.
- Replace repeatedly mispronounced words with approved synonyms.
- Spell brand names the way they should sound, consistently.
- Avoid numbers, abbreviations, and mixed-language terms unless tested.
- Listen to the full clip with headphones before approving.

Never approve a talking clip from the picture alone.

## Voice changes

Fixes:

- Reuse the saved character voice.
- Keep voice description, age, energy, dialect, and recording style identical.
- Avoid recreating the character or choosing a new voice mid-series.
- Compare new audio against an approved reference clip.

If the voice is wrong, the scene is wrong even when the face is right.

## Arabic text is broken

Symptoms: disconnected letters, wrong dots, reversed words, invented Latin letters, or a headline that looks Arabic but reads as nonsense.

Fixes:

- QA letter by letter.
- Shorten the headline.
- Generate the image without text and composite exact Arabic in editing.
- Keep phone numbers, prices, dates, and legal copy out of generated text.
- Reserve clean negative space in the prompt for composited text.

Repeated regeneration is not a text strategy. Exact text belongs in layout tools.

## Logo is wrong

A generated logo imitation is a defect.

Fixes:

- Remove logo generation from the prompt.
- Reserve a calm area for the official logo.
- Composite the official transparent logo in editing or design.
- Check size, contrast, safe margin, and that the logo is unchanged.

## Product label or shape changes

Fixes:

- Use the approved product image as a frame or ingredient.
- Ask for smaller motion and a locked camera.
- State that label, shape, colour, and proportions must remain unchanged.
- Avoid hands covering the label.
- Compare the result side by side with the original.

For regulated or exact packaging, prefer real photography plus editing over full generation.

## Motion is chaotic or camera drifts

Fixes:

- One action and one camera move per clip.
- Name the camera: locked, slow push-in, tracking beside subject, overhead.
- Remove competing background activity.
- Shorten the requested action to fit the clip.
- Use start/end frames for precise movement.

## Continuity breaks across a sequence

Check wardrobe, hairstyle, prop hand, location layout, time of day, light direction, screen direction, voice, and colour palette.

Fixes:

- Maintain a continuity sheet.
- Reuse identity and style blocks verbatim.
- Generate scenes in story order when possible.
- Review adjacent clips together before assembly.

## Generation fails or returns nothing

- Record the exact error, time, mode, model, and prompt version.
- Check account, subscription, region, and product status in the live interface.
- Simplify the prompt and remove possible policy-triggering ambiguity.
- Try one controlled sample, not a batch.
- Do not switch accounts, models, or tools silently.

## Credits cost more than expected

- Stop the batch.
- Compare quoted cost, actual cost, model, mode, duration, and output count.
- Report how far the batch reached and what remains.
- Get a new approved ceiling before continuing.

Prices and credit costs change; never rely on an old screenshot or document as a current quote.

## Uncertain submission

An uncertain submission is one where the request may have reached the service but no confirmed result returned: timeout, browser crash, network drop, or a stuck queue.

Rules:

1. Do not resubmit blindly; the first attempt may already be billed or queued.
2. Check the project history, queue, recent outputs, and credit balance.
3. Record time, prompt, mode, model, and expected cost.
4. Wait or reconcile through the product interface.
5. Retry only after the first attempt is confirmed absent or failed without charge, or after the owner explicitly accepts the duplicate risk.

## Batch reached a limit

Report precisely:

- Items completed and verified
- Items generated but not reviewed
- Items not attempted
- Model/mode used
- Credits spent, if known
- Blocker and next decision needed

Never silently downgrade the model, reduce quality, change aspect ratio, or skip QA to finish a batch.

## Repair or regenerate?

Repair in editing when the defect is outside the generated performance: logo, captions, footer, colour, crop, intro, outro, or audio level.

Regenerate when identity, hands, dialogue, voice, product label, or story action is wrong. Editing cannot honestly fix a wrong face or mispronounced line.

## ملخص عربي

قبل أي إعادة توليد، حدد العيب وغيّر عامل واحد بس. الوش يتصلح بالمراجع والشخصية المحفوظة، الإيد بتبسيط الحركة، النطق بإعادة كتابة الحوار باللهجة، النص العربي واللوجو بالتركيب في التصميم أو المونتاج، والطلب غير المؤكد ما يتعادش قبل التحقق عشان ممكن يكون اتحسب أو دخل الطابور فعلًا.
