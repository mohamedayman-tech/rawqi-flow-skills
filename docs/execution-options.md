# Execution Options

## طرق تنفيذ شغل Google Flow

This project documents production quality. It does not require one execution tool. The connection method — manual browser work or an automated adapter — is a separate decision that must be made with current product, account, and security information.

> **Status:** No execution method is endorsed by this document. Do not install, sign in, connect an account, or spend credits based only on this comparison.

## Option A: Manual browser workflow

The operator works directly in Google Flow in a browser, using the skills, prompt packs, brand profiles, and QA checklists from this repository.

Strengths:

- Uses the product interface directly.
- Human sees account, model, cost, queue, and result at every step.
- No third-party session handling.
- Best for learning, sensitive accounts, and small batches.

Limits:

- Repetitive clicking, downloading, naming, and record-keeping.
- Batch consistency depends on operator discipline.
- Harder to automate validation and production records.

Choose manual first when the account is important, the workflow is new, or the cost of a mistake is high.

## Option B: CLI adapter such as gflow-cli

A local command-line tool can submit jobs, manage characters or projects, download outputs, and expose operations to scripts.

Potential strengths:

- Repeatable batches and file naming.
- Structured manifests and production records.
- Credit caps and dry-run features may exist.
- Easier integration with local QA and assembly tools.

Risks to verify before any use:

- Is it official or unofficial?
- How does it authenticate, and where are cookies/session files stored?
- Does it send telemetry, prompts, media, or logs anywhere?
- Are updates pinned and auditable?
- Can a credit cap be overridden by a later call?
- Does a no-spend mode truly avoid all paid calls?
- What happens after an uncertain submission?
- Does it recreate characters instead of reusing saved ones?
- What account or terms risk comes from automation?

A CLI is code running with account access. Review it like production software, not like a prompt template.

## Option C: MCP adapter

An MCP server exposes Flow operations as tools an agent can call from an MCP client.

Potential strengths:

- Agent can plan, submit, poll, download, and record in one workflow.
- Tool schemas can enforce required fields and budgets.
- Works inside agent environments that already support MCP.

Risks to verify:

- Same authentication, telemetry, update, and account risks as any unofficial adapter.
- Tool permissions may be broader than the task needs.
- An agent can repeat a paid call quickly if guardrails are weak.
- Server transport must not expose account control to a network.

MCP is an interface, not a safety guarantee. Safety comes from permissions, caps, approvals, logging, and stop rules.

## Option D: Browser-automation adapter

Some tools drive a logged-in browser through automation protocols or extensions.

Potential strengths:

- Works through visible product screens.
- May preserve character and project context.

Risks to verify:

- Browser profile becomes a credential vault.
- Extensions and automation scripts need code review.
- Interface changes can break selectors and cause wrong clicks.
- A visible browser does not prove the action was safe or correctly billed.

Never share a browser profile, cookie export, session file, or HAR capture as a debugging shortcut.

## Comparison

| Question | Manual browser | CLI adapter | MCP adapter | Browser automation |
|---|---|---|---|---|
| Setup effort | Lowest | Medium | Medium | Medium |
| Batch speed | Slowest | Fast | Fast | Medium |
| Human visibility | Highest | Depends on logs | Depends on tool results | Medium |
| Credential exposure | Browser session | Local profile/token handling | Server + profile/token handling | Browser profile/extension |
| Credit guardrails | Human checks quote | Must verify caps | Must verify tool policy | Must verify clicks and retries |
| Auditability | Manual records | Potentially strong | Potentially strong | Often weaker |
| Account risk | Product-use risk only | Automation risk to assess | Automation risk to assess | Automation risk to assess |

## Non-negotiable guardrails

Whichever method is chosen:

1. Named account and named project before generation.
2. Approved script or concept before spend.
3. Approved model and mode; no silent downgrade.
4. Credit ceiling per sample and per batch.
5. Sample first, review, then batch.
6. No blind retry after an uncertain submission.
7. Stop on unusual-activity, verification, or account warnings.
8. Record prompt version, model, mode, credits, output, and QA result.
9. Keep credentials, cookies, profiles, and private brand assets out of repositories and chat.
10. Publishing remains a separate approval from generation.

## Evaluation procedure before adopting an adapter

1. Read the license and source availability.
2. Check maintenance, releases, issues, and security history.
3. Audit authentication, telemetry, network destinations, update mechanism, and local storage.
4. Pin a version; do not float to latest during production.
5. Test read-only operations first.
6. Test one low-cost sample with an explicit cap.
7. Verify character and voice reuse before series work.
8. Test failure behaviour: timeout, duplicate submission, limit reached, wrong model.
9. Decide who owns the machine, profile, backups, and kill switch.
10. Document the approved configuration and rollback path.

## Decision guidance

- **Learning or sensitive client work:** manual browser.
- **Repeated approved batches:** evaluate a CLI or MCP adapter after audit.
- **Agent-operated production:** MCP only with strict tool permissions and server-side caps.
- **Any method that cannot prove cost, identity reuse, and failure behaviour:** not ready for production.

The skills in this repository stay useful across all options because they define the brief, identity, prompts, QA, and delivery record independently of the execution layer.

## ملخص عربي

قرار الربط لسه مش محسوم: الشغل اليدوي من المتصفح أوضح وأأمن للبداية والحسابات الحساسة، وCLI أو MCP أسرع للدفعات لكن محتاجين فحص أمان وصلاحيات وسقف كريديت وموافقة قبل أي تثبيت أو تسجيل دخول أو صرف. الـSkills هنا طبقة جودة وإنتاج، مش توصية بتثبيت أداة معينة.
