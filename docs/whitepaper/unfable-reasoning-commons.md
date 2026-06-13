# UNFABLE Reasoning Commons

## Abstract

UNFABLE is a public, always-free reasoning commons released under the MIT
license. It lets people run a local validation node, inspect what leaves their
machine, and voluntarily contribute sanitized reasoning pattern bundles that
improve an open reasoning harness for everyone.

The project is not a model, not a model clone, and not a system for extracting
private or proprietary behavior. It is a way to make reasoning work more
transparent, reproducible, and community-owned.

## The Thesis

The next advantage in AI will not come only from larger closed models. It will
also come from better public structure around the models people already use:
clearer context, better task decomposition, safer local validation, stronger
evaluation, and shared patterns that compound across a community.

UNFABLE treats those patterns as commons infrastructure.

## Why This Exists

Frontier AI capability can appear suddenly, disappear quickly, and remain locked
behind private infrastructure. Communities lose access not only to the model, but
to the working patterns they discovered while using it.

UNFABLE takes a different path. It preserves public-safe reasoning patterns,
workflow structures, rubrics, and validation loops in a form that can be used by
any model. Point a model at the harness and the commons does the rest.

The full-node analogy is intentionally credited: Bitcoin Core showed how public
rules and local validation can create resilient infrastructure. UNFABLE applies
that lesson to reasoning workflows rather than currency.

UNFABLE also credits TRIBE v2 and MiroFish as contextual prior art for response
pattern modeling and agentic simulation. Their source code is not vendored into
UNFABLE v0; their observed licenses are documented in `NOTICE`.

## The Hook For Contributors

Run the node because it makes your own work better.

If you contribute safer redaction, everyone gets safer redaction. If you
contribute better rubrics, every model pointed at the harness gets better
feedback. If you contribute public-safe reasoning patterns, the shared harness
gets sharper. There is no private club behind the door. The commons is the
product.

The immediate incentive is not money or status. The incentive is better outcomes
from the tools you already use.

## The Commons Loop

1. Run a local UNFABLE node.
2. Validate and sanitize on your own hardware.
3. Review the public-safe contribution bundle.
4. Contribute voluntarily.
5. Everyone benefits as the harness improves.

The node does not upload automatically. The user reviews the bundle first.

## What The Harness Does

UNFABLE is a folder contract, node contract, and evaluation contract:

- the folder contract tells an agent where it is and what stage it is in
- the node contract tells a contributor what is inspected and what is removed
- the evaluation contract tells the commons whether a change improved outcomes

This means UNFABLE can be used with many models. A local model, a hosted model,
Codex, Claude, GPT-5.5, or another agent should be able to read the same harness
and benefit from the same public structure.

## No Tiers

UNFABLE has no paid tiers, no VIP unlocks, no early-access hierarchy, and no
reputation gate. Participation is not a purchase and not a claim to superior
status.

The reward for participation is better outcomes. If people contribute useful,
public-safe patterns, the harness improves for everyone, including the people
who contributed.

## Contributor Rights

Every node runner should be able to:

- inspect the node behavior
- run validation locally
- review outputs before sharing
- decline contribution
- use the harness for free
- fork the MIT-licensed UNFABLE code
- participate with equal provisional say when running a valid node

## Local Validation

The validation node runs on the contributor's hardware. It should show:

- what source files it inspected
- what sensitive material it removed
- what aggregate metadata it kept
- what contribution bundle it produced
- whether the bundle is public-safe

The node must not include hostnames, usernames, absolute paths, machine IDs, raw
transcripts, API keys, secrets, or private project names in public output.

## Contribution Bundles

The v0 contribution bundle is sanitized and reviewable. It may contain:

- aggregate token and usage counts
- pattern summaries
- quality notes
- redaction reports
- pseudonymous node signatures

It must not contain raw logs or raw private transcripts.

## What Counts As Quality

Quality is not volume. A large unsafe dump is not useful.

High-quality contributions are:

- public-safe
- inspectable
- reproducible
- tied to a clear reasoning workflow
- useful across more than one model
- covered by a redaction report or test fixture
- easy for another node runner to understand

This keeps the incentive aligned: contribute what improves the commons, not what
maximizes noise.

## Governance

UNFABLE begins with equal provisional governance for everyone who runs a node. A
node key is generated randomly and locally. It is not derived from a machine,
user account, hostname, or path. One validated node key maps to one provisional
vote.

This is not a production DAO and not a token sale. Sybil resistance is deferred
until there is a real network and a real governance problem to solve.

## Contributor Call

UNFABLE needs people who can improve the first public pieces:

- local-node redaction
- public-safe bundle shape
- fake fixtures for sanitizer tests
- model-agnostic prompt contracts
- reasoning evaluation rubrics
- plain-language docs for nontechnical node runners
- upstream/license attribution hygiene

The first useful contribution is not a huge upload. It is a small, safe,
reviewable improvement that makes the commons easier to trust.

## Safety Boundary

UNFABLE does not clone models, extract hidden prompts, redistribute raw model
outputs as a corpus, bypass provider policies, or claim export-control
circumvention. It works with user-owned or opt-in material and converts that
material into public-safe reasoning patterns.

The commons succeeds only if contributors can trust that local validation is
honest and that public bundles are safe to publish.

## First Ship

The first ship is whitepaper/docs-first and node-local:

- a public product contract
- a local validation node specification
- equal-node governance framing
- deterministic workspace validation
- a public-safe local usage scanner as the first proof of local validation
- an MIT license

No automatic upload, no raw-log contribution, and no networked collection are in
v0.
