# Google Flow Modes and Models

## أوضاع Google Flow واختيار النموذج

This guide explains how to choose a Google Flow working mode before writing prompts or spending credits. It is a production reference, not a price list.

> **Verification note:** Flow's interface, model names, clip lengths, credit costs, and account limits change. Treat every model and cost statement in this document as something to verify in the live product on the day of production. Last editorial review: 2026-12-20. Do not quote a fixed price or credit cost from this file.

## Start with the job, not the model

Ask these questions first:

1. Is the output a still image, a single clip, or a sequence?
2. Must a face, product, place, or voice stay identical across outputs?
3. Do we already have approved start or end frames?
4. Is dialogue required, and in which dialect?
5. Is the final asset a social post, an ad, a lesson, a story scene, or a product demo?
6. What is the approved credit ceiling for the sample and for the batch?

The answers choose the mode. The model is chosen last, inside that mode.

## Mode map

| Mode | Best for | Main strength | Main risk | Use when |
|---|---|---|---|---|
| Text to Video | New scenes from a written idea | Fastest way to explore | Identity can drift between clips | No reference asset must be preserved |
| Frames to Video | Animating approved start/end images | Strong control of composition | Motion between frames can distort hands, text, or products | The first frame already looks right |
| Ingredients to Video | Recurring character, product, object, or place | Reference-guided consistency | Too many ingredients can fight each other | Identity matters more than novelty |
| Extend | Continuing an existing clip | Keeps momentum and scene context | Errors compound; dialogue and faces can drift | The previous clip is approved and only needs more time |
| Scene Builder | Multi-shot sequences | Planning shots as one production | Weak shot planning creates continuity breaks | The story needs several connected shots |
| Characters | Saved character and voice workflows | Repeatable presenter identity | Recreating a character can change face or voice | A series uses the same speaking character |
| Image generation / edit | Posts, stories, thumbnails, product images, repairs | Fast stills and targeted edits | Arabic text, logos, and hands need strict QA | The deliverable is a still or a reference frame |

## Text to Video

Use Text to Video for exploration, mood tests, environments, and scenes where no exact identity must survive.

Write the prompt as a shot, not as a paragraph of wishes:

- Subject and action
- Environment
- Camera position and movement
- Lighting and visual style
- Dialogue or sound, if any
- Constraints: people count, hands, props, text, logo

Generate one sample before a batch. If the sample invents the wrong character, product, or place, do not solve it by generating ten more copies. Move to Frames or Ingredients.

## Frames to Video

Use Frames when composition matters: product hero shots, before/after, a presenter already framed correctly, or a scene that must begin or end on an exact image.

Rules:

- Approve the still frame before animating it.
- Keep the requested motion physically simple.
- Say what must stay still: product label, logo area, background sign, camera, or character position.
- Avoid asking for large hand gestures near faces or products unless the shot requires them.
- If an end frame is supplied, make sure both frames agree on identity, wardrobe, lighting direction, and camera height.

Frames are also the safest repair path: fix the still image first, then animate the approved still.

## Ingredients to Video

Use Ingredients when references carry the identity: a character, a product, a uniform, a room, or a recurring object.

Rules:

- Use the smallest ingredient set that locks identity.
- Name each ingredient's role in the prompt: who the person is, what the product is, where the scene happens.
- Keep a verbatim character block and style block across scenes.
- Do not add a second person, a new product variant, or a competing location "for variety" inside an identity-locked series.
- Review the first scene for face, wardrobe, prop, and voice before producing the rest.

## Extend

Extend is for continuing an approved clip, not for rescuing a weak one.

Before extending, check:

- The last seconds are clean: face, hands, mouth, prop, and camera.
- The next action follows naturally from the current motion.
- Dialogue continues in the same voice, dialect, and energy.
- The extension has one clear purpose: finish the sentence, complete the action, reveal the product, or land the call to action.

If the source clip already contains a defect, regenerate or repair the source. Extending a defect usually makes it longer, not better.

## Scene Builder

Scene Builder is a planning discipline as much as a product feature. Build the sequence on paper first:

| Field | What to decide |
|---|---|
| Story beat | What changes in this shot? |
| Shot size | Wide, medium, close-up, insert, overhead |
| Identity lock | Character, product, place, wardrobe, voice |
| Action | One readable physical action |
| Dialogue | Exact approved line, if any |
| Transition | Cut, match action, camera move, or extend |
| QA focus | Face, hands, text, prop, pronunciation, continuity |

Keep one beat per generated clip. A clip that must introduce, explain, demonstrate, and sell at the same time usually does all four badly.

## Characters

Saved characters are for series work: presenters, experts, mascots, and brand faces.

Production rules:

- Reuse the saved character and saved voice; do not recreate them casually.
- Record the character name, reference assets, voice description, wardrobe, and forbidden variations in the brand profile.
- Approve the script before generation, especially dialect dialogue.
- Test one scene for pronunciation, lip movement, hands, and framing before a batch.
- Add logos, captions, intro, and outro in editing. Do not ask the generator to invent brand assets inside the scene.

## Image generation and editing

Use image mode for social designs, article heroes, thumbnails, product scenes, reference frames, and repairs.

Decide early how text will be handled:

1. **Generated text** only when the model proves it can render the exact words cleanly.
2. **Composited text** when Arabic wording, prices, phone numbers, or legal copy must be exact.
3. **Hybrid** when the image carries a short headline and editing adds logo, footer, and details.

Official logos are composited from the official file. A generated imitation of a logo is a defect, not a shortcut.

## Choosing a model

Model availability differs by account, region, subscription, and date. Choose by verified capability, not by habit:

- Need dialogue and character continuity? Prefer the model/mode combination that proves it in a sample.
- Need speed for exploration? Use a lighter option for drafts, then the approved quality option for finals.
- Need exact stills and text? Judge the image model on Arabic text, hands, product labels, and logo-safe composition.
- Need longer or multi-shot work? Judge continuity across cuts, not a single pretty clip.

Never silently downgrade the approved model. If the approved model is unavailable, limited, or more expensive than expected, stop and report: what was approved, what changed, how far the batch reached, and what decision is needed.

## Credit discipline

- Quote before spend whenever the product shows a cost.
- Approve a ceiling per sample and per batch.
- Generate a sample first.
- Record model, mode, prompt version, credits, and result for every item.
- An uncertain submission may already be billed. Reconcile before retrying.
- A failed generation is information. Change one variable at a time: mode, reference, prompt, action, or model.

## Quick decision tree

- Exact person or product must return? **Ingredients or Characters.**
- Exact opening composition already approved? **Frames.**
- Approved clip only needs more time? **Extend.**
- Several connected shots? **Scene Builder.**
- Still design or reference frame? **Image generation/edit.**
- None of the above? **Text to Video sample.**

## ملخص عربي

اختر الوضع حسب الشغل: شخصية أو منتج ثابت يبقى Ingredients أو Characters، صورة بداية معتمدة تبقى Frames، تكملة كليب سليم تبقى Extend، مشاهد مترابطة تبقى Scene Builder، وتصميم ثابت يبقى توليد أو تعديل صورة. النموذج والتكلفة يتراجعوا من المنتج الحي يوم الإنتاج، ومفيش تخفيض نموذج أو صرف كريديت من غير موافقة وسقف واضح.
