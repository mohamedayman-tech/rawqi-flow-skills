---
name: batch-production-and-assembly
description: Plan, run, resume, assemble, and deliver batches of Google Flow images and videos with a production manifest, dry-run credit budget, queue states, sample gates, uncertain-submission reconciliation, consistent naming, intro and outro handling, logo overlay, FFmpeg assembly concepts, QA, and delivery records. Use for multi-scene videos, dated social batches, product sets, and any paid generation run that must be resumable and auditable.
---

# Batch Production and Assembly

## Purpose

Use this skill when production is bigger than one image or clip: a multi-scene video, a dated social batch, a product set, a character series, or any paid Flow run that needs a budget, queue, resume point, assembly, and delivery record.

The goal is controlled production: approve the plan, estimate credits before spending, generate a sample, run the queue in order, record every result, reconcile uncertainty before retrying, assemble cleanly, and deliver files that can be traced back to brief, prompt, model, and approval.

This skill is tool-agnostic. It works with manual Google Flow use in a browser, an approved CLI, or an approved MCP adapter. It does not authorize installing automation, signing in, sharing sessions, or spending credits. Those require explicit approval for the named account, project, model, and budget.

## Non-negotiable rules

1. **Manifest before generation.** Every item exists in the manifest before it exists in Flow.
2. **Dry-run before spend.** Estimate item cost, batch cost, retry allowance, and hard ceiling before the first paid generation.
3. **Sample gate before batch.** Approve the hardest representative item before scale.
4. **One state per item.** Every item is queued, running, uncertain, review, approved, rejected, assembled, or delivered.
5. **No blind retry.** An uncertain submission may already be accepted or billed. Reconcile first.
6. **No silent model downgrade.** If the approved model is limited, stop and report progress and blocker.
7. **Official assets in editing.** Logo, intro, outro, captions, footer, and CTA are composited from approved files, not regenerated.
8. **Delivery is recorded.** File names, versions, credits, QA, approvals, and destinations are written down.

## Production manifest

Create one manifest per production run. YAML is readable for planning; JSON is better for automation. Keep private client data out of public repositories.

```yaml
production:
  id: "2026-12-20_brand_campaign"
  title: "Campaign title"
  owner: "approver name or role"
  account_profile: "named profile"
  flow_project: "named project"
  route: "manual-browser | approved-cli | approved-mcp"
  model_approved: "named model"
  aspect_ratio: "9:16"
  credit_ceiling_total: 100
  retry_allowance_credits: 20
  sample_item: "scene-01"
  output_folder: "approved-output-path"

items:
  - id: "scene-01"
    type: "video"
    purpose: "hook"
    prompt_version: 1
    dialogue_verbatim: "الحوار المعتمد حرفيًا"
    references:
      - role: "character"
        asset: "approved-character-reference"
      - role: "product"
        asset: "approved-product-reference"
    estimated_credits: 10
    credit_ceiling: 10
    status: "queued"
    attempts: 0
    output_file: null
    qa: null
    notes: ""
```

Required fields for every item:

- Stable item ID
- Type and purpose
- Prompt or prompt-pack reference and version
- Reference roles
- Exact dialogue or in-image text when applicable
- Model and aspect ratio
- Estimated credits and per-item ceiling
- Status, attempts, output file, QA result, and notes

## Dry-run credit budget

Before generation, produce a budget table:

| Item | Type | Model | Estimate | Ceiling | Retry allowance |
|---|---|---|---:|---:|---:|
| scene-01 | video | approved model | 10 | 10 | 10 |
| scene-02 | video | approved model | 10 | 10 | 0 |
| packshot | image | approved model | 0 | 0 | 0 |

Rules:

- Use the live Flow quote when available; do not treat old prices as permanent.
- Separate base cost, retry allowance, and hard ceiling.
- Name who approved the ceiling.
- Stop before any item that would exceed its ceiling or the batch ceiling.
- Record actual credits after every item, not only at the end.
- Free or zero-credit image routes still need model approval and QA.

Dry-run output:

```markdown
## Dry run

- Items: 7
- Estimated base credits: 70
- Retry allowance: 20
- Hard ceiling: 90
- Sample item: scene-01
- Approval needed from: named approver
- Stop condition: any quote above item ceiling or model unavailable
```

## Queue states

Use a small state machine and update it immediately:

```text
queued -> running -> review -> approved -> assembled -> delivered
queued -> running -> uncertain -> review | queued | rejected
review -> rejected -> queued (new prompt version)
```

State meanings:

- `queued`: ready, not submitted
- `running`: submitted and waiting for a confirmed result
- `uncertain`: submission outcome or billing is not confirmed
- `review`: file exists and awaits QA or human approval
- `approved`: passed QA and may enter assembly or delivery
- `rejected`: failed QA; reason recorded
- `assembled`: included in a merged/exported deliverable
- `delivered`: sent or saved to the approved destination

Never mark an item approved because it generated. Generation is not approval.

## Sample gate

Choose the sample that proves the riskiest assumption:

- Speaking character: face, voice, pronunciation, hands, framing
- Product video: label, grip, action, packshot
- Image set: Arabic text, logo, footer, scene variety
- Image edit: identity/product preservation and edges
- New model or route: cost quote, output quality, download, naming

Approve the sample against written criteria. If it fails, change script, prompt, reference, shot, or route before batch generation. Record the approved prompt version; do not quietly drift prompts mid-batch.

## Running the queue

Run in manifest order unless dependencies require another order.

For each item:

1. Confirm account profile, Flow project, model, aspect ratio, and ceiling.
2. Confirm references and exact text/dialogue.
3. Mark item `running` with start time and attempt number.
4. Submit once.
5. Record confirmed result, actual credits, output file, and generation ID when available.
6. Download or save to the approved folder immediately.
7. Mark `review` and run QA.
8. Continue only if budget and quality gates still pass.

Parallel work is allowed only when items are independent, the account/route supports it safely, and state tracking remains exact. Sequential production is preferred for character series, product identity, and any route with uncertain billing.

## Uncertain submissions

Treat these as uncertain:

- Browser refresh, crash, timeout, or lost connection after submit
- Automation error after the request may have reached Flow
- Missing result but credits changed
- Result appears without a matching local record
- Duplicate results for one attempt

Reconciliation steps:

1. Stop new submissions for that item.
2. Mark it `uncertain`; record time, prompt version, model, and last visible state.
3. Check Flow project history/results and credit balance or quote history when available.
4. Search downloaded/output folders for the item.
5. Decide one outcome: result found, billed without result, not submitted, or still unknown.
6. Only then retry, revise, or escalate to the approver.

Never press generate again to "see what happens" on a paid uncertain item.

## Naming and folders

Use names that sort correctly and reveal status without opening files:

```text
2026-12-20_brand_campaign_scene-01_v1.mp4
2026-12-20_brand_campaign_scene-01_v2.mp4
2026-12-20_brand_campaign_scene-01_approved.mp4
2026-12-20_brand_campaign_final_v1.mp4
2026-12-20_brand_campaign_final_approved.mp4
```

Folder pattern:

```text
production-id/
  00-brief/
  01-references/
  02-prompts/
  03-generated/
  04-review/
  05-approved/
  06-assembly/
  07-delivery/
  manifest.yaml
  production-record.md
```

Keep rejects until the production is accepted, then archive or delete according to the owner's retention rule. Do not mix drafts into the delivery folder.

## Assembly plan

Before assembly, confirm:

- Approved scene order and durations
- Intro and outro files, used exactly as supplied
- Logo overlay file, position, size, opacity, and safe zone
- Captions, subtitles, footer, CTA, and end card
- Music, voice, sound effects, loudness, and silence gaps
- Aspect ratio, resolution, frame rate, codec, and platform export
- Thumbnail or cover frame

Standard short-video structure:

```text
approved intro -> scene 01 -> scene 02 -> ... -> packshot/CTA -> approved outro
```

Logo rules:

- Use the official transparent logo.
- Place it in editing, not inside generated scenes.
- Keep it clear of faces, product label, captions, and platform UI.
- Do not stretch, recolour, outline, or animate it unless the brand profile allows it.
- Check the first, middle, and last frames after export.

## FFmpeg assembly concepts

FFmpeg is useful for deterministic assembly, resizing, caption burn-in, loudness checks, and exports. Treat commands as production code: test on copies, record versions, and inspect output.

Conceptual operations:

- **Normalize clips:** same resolution, frame rate, pixel format, audio sample rate, and channel layout before concatenation.
- **Concatenate:** join intro, scenes, packshot, and outro in manifest order.
- **Trim/pad:** remove dead frames or pad the end frame so CTA text can be read.
- **Overlay logo:** composite transparent PNG at approved position and scale.
- **Captions:** burn in approved subtitles or deliver sidecar captions when the platform supports them.
- **Audio:** normalize loudness, avoid clipping, keep dialogue intelligible over music.
- **Export variants:** master file plus platform sizes; never overwrite the master with a compressed social export.
- **Verify:** duration, streams, resolution, frame rate, audio presence, file size, and visual spot checks.

Example concept only; adapt paths and settings to the approved production:

```bash
ffmpeg -i scene-01.mp4 -i logo.png \
  -filter_complex "[1:v]scale=220:-1[logo];[0:v][logo]overlay=W-w-40:40" \
  -c:a copy scene-01-logo.mp4
```

Do not run destructive batch commands over originals. Write to a new versioned output and keep the approved source clips.

## QA gates

### Before generation

- [ ] Brief, script/concept, claims, and exact text approved
- [ ] Brand profile and references approved
- [ ] Account, project, route, model, and aspect ratio named
- [ ] Dry-run budget and hard ceiling approved
- [ ] Sample item selected

### During production

- [ ] Manifest state updated per item
- [ ] Actual credits recorded
- [ ] Uncertain items reconciled before retry
- [ ] Quality drift stops the batch
- [ ] Downloads saved and named immediately

### Before assembly

- [ ] Every scene/image approved
- [ ] Dialogue, pronunciation, Arabic text, logo, and claims checked
- [ ] Intro/outro/logo/caption assets are official versions
- [ ] Scene order and durations match the storyboard

### Before delivery

- [ ] Final export watched or viewed end to end
- [ ] Audio, captions, safe zones, and end frame checked
- [ ] Master and platform exports separated
- [ ] Delivery record complete
- [ ] Publishing approval recorded separately from production approval

## Resume protocol

When work resumes after a pause, interruption, or handoff:

1. Read the manifest and production record first.
2. Identify approved, review, uncertain, rejected, and queued items.
3. Reconcile uncertain items before new submissions.
4. Confirm remaining budget and model availability.
5. Restate the next item, prompt version, and ceiling.
6. Continue from the first incomplete item; do not regenerate approved work.

Handoff note:

```markdown
## Resume point

- Production:
- Approved items:
- In review:
- Uncertain:
- Next item:
- Credits used / ceiling:
- Blocker:
- Approver needed for:
```

## Delivery record

```markdown
# Production Delivery Record

- Production ID:
- Date:
- Brand/client profile:
- Route: manual browser / approved CLI / approved MCP
- Account profile and Flow project:
- Model approved:
- Manifest version:
- Items planned / completed / approved:
- Estimated credits:
- Actual credits:
- Retry credits:
- Uncertain submissions and resolution:
- Assembly settings:
- Intro/outro/logo assets:
- Master file:
- Platform exports:
- QA result:
- Approved by:
- Delivered to:
- Publishing status: not published unless separately approved
```

## Failure handling

- **Budget quote too high:** stop before submission; reduce scope or seek new approval.
- **Model unavailable/limited:** stop, report completed count and remaining items; do not downgrade silently.
- **Repeated quality failure:** pause batch, fix reference/script/prompt, approve a new sample.
- **Download missing:** check Flow result and local folders before regenerating.
- **Assembly mismatch:** normalize clip specs; do not force concatenation of incompatible streams.
- **Audio problem:** check dialogue, music level, sample rate, clipping, and caption timing before export.
- **Approval missing:** deliver for review only; do not publish or schedule.

## Completion report

Report production in numbers:

```text
Planned: 7 items
Approved: 7
Rejected versions: 2
Credits estimated: 70
Credits actual: 80
Uncertain submissions: 0
Final export: file name
Status: ready for review / approved / delivered
Next step: named approval or publishing decision
```

A batch is complete only when files, QA, credits, and delivery record agree.
