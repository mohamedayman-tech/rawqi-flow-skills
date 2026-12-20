---
name: flow-product-videos
description: Plan and produce product, advertisement, UGC-style, hero, and demo videos in Google Flow and Veo with approved claims, locked product identity, storyboard, packshot, voice or on-screen text, call to action, credit gates, and QA. Use when a product must stay visually exact while scenes show the problem, use, benefit, proof, offer, and final branded packshot.
---

# Flow Product Videos

## Purpose

Use this skill to turn a product brief into a short, credible, platform-ready video without letting the generator redesign the product, invent claims, or lose the call to action. The product is the hero and the source of truth; scenes exist to show the problem, the use, the benefit, and the next step.

This skill covers:

- Product hero videos
- Short advertisements and social reels
- UGC-style presenter or customer scenes
- Hands-on demos and how-it-works clips
- Before-and-after product stories
- Launch, offer, seasonal, and retargeting videos
- Image-to-video from an approved product photo
- Multi-scene product narratives ending in a packshot

Load the client brand identity first. If a recurring speaking character is the main presenter, also use the consistent talking-character workflow. If the video is a general story or explainer without a commercial product, use the general Flow video workflow.

## Non-negotiable rules

1. **Product identity is locked.** Shape, colour, label, logo, packaging, size impression, and readable text must match the approved reference.
2. **Claims must be approved.** Never invent performance, health, financial, environmental, certification, discount, scarcity, or testimonial claims.
3. **Script before credits.** Approve hook, scenes, dialogue, on-screen text, offer, and CTA before generation.
4. **Sample before batch.** Generate the hardest scene first: usually the hand-held product, label close-up, or speaking presenter.
5. **Packshot is planned, not hoped for.** Reserve the final scene for a clean product hero shot with logo, offer, and CTA added or verified in editing.
6. **Official logo stays official.** Add the transparent logo in editing; do not ask Veo to invent or redraw it.
7. **Arabic is verbatim.** Dialogue, captions, product names, prices, and CTA text must match approved wording exactly.
8. **No silent downgrade or blind retry.** Report model limits and reconcile uncertain paid submissions before generating again.

## Intake

```yaml
product_video:
  product_name: "approved name"
  product_reference: "official photo or packshot"
  brand_profile: "approved brand profile"
  audience: "who this is for"
  platform: "Instagram Reel | TikTok | YouTube Shorts | Facebook | website"
  aspect_ratio: "9:16"
  duration_seconds: 24
  objective: "awareness | demo | offer | retargeting | launch"
  hook: "approved opening line or visual"
  problem: "customer problem"
  benefit: "approved benefit"
  proof: "approved demonstration or evidence"
  offer: "approved offer or none"
  cta: "approved call to action"
  voice: "saved character | presenter | voiceover | music only"
  on_screen_text: []
  claims_approved: []
  claims_forbidden: []
  model_approved: "named Veo model"
  credit_ceiling_total: 0
  sample_scene: 1
```

Do not fill missing commercial facts by invention. If price, discount, delivery, guarantee, certification, or result is not approved, leave it out or mark it as a question for the client.

## Choose the format

### Hero video

Best for launch pages, product pages, and premium social posts. Minimal dialogue, strong light, material detail, slow camera movement, clean packshot. The product must remain readable and undistorted.

### Demo video

Best when use needs explanation. Show hands performing one clear action per scene: open, apply, connect, pour, press, assemble, clean, or compare. Every action must be physically plausible and finish inside the clip.

### UGC-style video

Best for social proof and native-feeling ads. A presenter speaks naturally to camera, holds the product at a readable distance, and demonstrates one benefit. Do not fabricate a customer testimonial. If the presenter is fictional or AI-generated, follow platform and client disclosure rules.

### Problem-solution ad

Structure: pain point, product introduction, use, visible result, offer, CTA. The result must be demonstrable and approved, not magical.

### Before-and-after

Use matched angle, light, crop, and subject position. Do not exaggerate the before state or invent an after result. Label sides only with approved text such as "قبل" and "بعد".

## Storyboard

Build a beat sheet before prompts:

| Scene | Seconds | Purpose | Visual | Dialogue / VO | On-screen text | Product lock |
|---:|---:|---|---|---|---|---|
| 1 | 0-3 | Hook | Problem in close view | Approved hook | Short hook | Product enters clearly |
| 2 | 3-8 | Introduce | Presenter holds product | Name and use | Product name | Label readable |
| 3 | 8-16 | Demo | Hands use product | One benefit | Benefit | Shape and label unchanged |
| 4 | 16-21 | Proof/result | Visible outcome | Approved proof | Proof point | No invented claim |
| 5 | 21-24 | Packshot/CTA | Clean hero shot | CTA | Offer and CTA | Official logo in editing |

Adapt scene count to the approved model clip length. One scene should carry one action and one message. Do not cram hook, demo, proof, price, and CTA into a single generated clip.

## Product lock block

Create a verbatim block and reuse it in every scene prompt:

```text
Product lock: the exact [product] from the reference image, [shape], [colour], [material/finish], [cap/lid/handle], [label layout], [logo position], [size impression]. Keep the product design, label, logo, colours, and proportions unchanged in every scene. Do not redesign the packaging or invent text.
```

Add handling rules:

```text
The product is held naturally in one hand at chest height, label facing camera, large enough to read but never covering the presenter's face. Exactly two hands are visible. Fingers wrap around the sides without covering the logo.
```

For packshot:

```text
Clean studio packshot of the exact reference product on [surface], centred, label facing camera, soft shadow, generous empty space above for the official logo and below for the call to action. No generated text, badge, price, or logo.
```

## Claims discipline

Separate facts into three lists:

- **Approved claims:** supplied by the client or verified source.
- **Visual demonstrations:** actions the video can show without promising a result.
- **Forbidden claims:** anything unproven, regulated, comparative, or not supplied.

Examples of claims that require explicit approval:

- Health, beauty, weight, pain, or treatment results
- Income, savings, sales, or performance percentages
- "Best", "first", "only", "#1", or competitor comparisons
- Certifications, awards, laboratory tests, or endorsements
- Discount, free delivery, warranty, stock scarcity, or deadline
- Environmental or safety guarantees

Write dialogue from approved claims only. If a benefit cannot be proven, show the use and let the viewer infer value without stating a false result.

## Script and voice

Choose one audio route:

1. **Saved character voice:** use the approved character and voice; never choose a new voice mid-series.
2. **Presenter dialogue:** short natural lines, one flowing sentence per scene, no stops that break delivery.
3. **Voiceover:** record or generate separately when lip sync is not required; keep product action visible.
4. **Music and captions only:** useful for hero and demo clips; captions must carry the message without sound.

For Egyptian Arabic UGC, write spoken Cairene, not formal written Arabic. Example approved line:

```text
"أنا جرّبت المنتج ده في شغلي اليومي، وأكتر حاجة عجبتني إنه سهّل عليّ الخطوة اللي كانت بتاخد وقت."
```

Use that only as a style example; replace the claim with client-approved wording. Word-check names, numbers, prices, and product terms before generation. Avoid words the voice repeatedly mispronounces; rewrite the line instead of forcing the model.

## On-screen text

Keep generated text minimal. Prefer captions and CTA in editing.

Rules:

- One message per scene.
- Short headline, large readable type, safe-zone placement.
- Arabic text copied verbatim and proofread letter by letter.
- Price, phone, website, discount, and deadline only when approved.
- Logo and footer composited from official assets.
- Captions must not cover product label, hands, face, or platform controls.

Example CTA:

```text
"اطلب دلوقتي من الموقع"
```

Do not add a phone number, price, or urgency claim unless the brief approves it.

## Prompt pack

For every scene, record:

```json
{
  "scene": 1,
  "purpose": "hook",
  "duration_seconds": 8,
  "reference_roles": {
    "image_1": "exact product",
    "image_2": "presenter identity"
  },
  "product_lock_verbatim": "Exact product description reused word for word.",
  "shot": "Vertical medium shot, presenter waist-up, product label facing camera",
  "action": "Presenter lifts the product into frame and points to the label",
  "environment": "Bright real kitchen, shallow background detail",
  "camera": "Static eye-level camera with a slow push-in",
  "dialogue_verbatim": "الحوار المعتمد حرفيًا",
  "audio": "Natural Egyptian Arabic delivery, continuous sentence, light room tone",
  "constraints": [
    "Exactly two hands",
    "No second person",
    "No generated logo or price",
    "Product label unchanged"
  ],
  "credit_ceiling": 10
}
```

Write visual prompts in detailed English. Keep dialogue and in-image Arabic verbatim.

## Scene production order

1. Approve brief, claims, script, storyboard, model, and credit ceiling.
2. Generate the hardest sample scene.
3. Review product identity, hands, label, pronunciation, and action.
4. Fix the lock block or script before generating the rest.
5. Generate remaining scenes in story order.
6. Review each clip before assembly.
7. Build packshot and CTA in editing with official logo and approved text.
8. Export platform versions and record credits, versions, and approvals.

Do not generate the full batch to discover that the label cannot survive a hand-held close-up.

## Packshot and CTA

The final seconds must answer: what is it, why care, what next?

Packshot checklist:

- Exact product, centred or rule-of-thirds placement
- Label facing camera and readable
- Clean background inside brand colours
- Official logo composited unchanged
- Approved offer only
- One CTA, readable without sound
- Safe zones clear
- End frame holds long enough to read

If generated packshot distorts the label, use the official product photo with a generated or designed background, subtle camera movement, and edited logo/CTA.

## QA checklist

### Product and brand

- [ ] Same product shape, colour, label, logo, and packaging in every scene
- [ ] Product size impression is plausible
- [ ] Hands do not cover logo or key label text
- [ ] Brand colours, wardrobe, environment, and tone match the profile
- [ ] Official logo added in editing, not generated

### Claims and script

- [ ] Every claim is approved
- [ ] No invented price, discount, guarantee, certification, or testimonial
- [ ] Dialogue matches approved wording
- [ ] Pronunciation of product name, numbers, and CTA is correct
- [ ] Captions match dialogue and Arabic spelling

### Visual quality

- [ ] Exactly the approved number of people and hands
- [ ] Action is physically plausible and completes in the clip
- [ ] No morphing product, melting label, extra fingers, or duplicated props
- [ ] Camera movement does not crop face, hands, product, or CTA
- [ ] Lighting and colour are consistent across scenes
- [ ] Packshot is clean, readable, and held long enough

### Platform and delivery

- [ ] Aspect ratio, duration, captions, and safe zones fit the platform
- [ ] First frame works as a thumbnail
- [ ] Audio is clear with and without captions
- [ ] File names, versions, model, and credits are recorded
- [ ] Client approval recorded before publishing

## Failure handling

- **Label drift:** move product farther from camera, simplify motion, use official packshot, or composite label/product in editing.
- **Hands fail:** change grip, reduce hand movement, use tabletop demo, or split the action across scenes.
- **Claim risk:** remove the line; do not soften an unproven claim into a misleading implication.
- **Pronunciation fail:** rewrite the word or sentence; do not keep regenerating the same line unchanged.
- **Presenter drift:** return to identity reference and sample gate.
- **Uncertain submission:** reconcile before retry.
- **Model limit:** stop and report completed scenes, remaining scenes, and credits used.

## Delivery record

```markdown
# Product Video Record

- Product:
- Brand profile:
- Format:
- Platform and size:
- Claims approved:
- Script approved by:
- Model:
- Scenes completed:
- Credits used:
- Packshot source:
- Logo/CTA added in editing:
- QA result:
- Approved export:
```
