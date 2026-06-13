# Upstream Attribution

UNFABLE is MIT-licensed. It gives credit to upstream projects and references
without importing private data or pretending inspiration is ownership.

## Bitcoin Core

Bitcoin Core inspired the UNFABLE full-node framing: local validation, public
rules, community-run verification, and resilient participation without a central
gatekeeper.

- Upstream: https://github.com/bitcoin/bitcoin
- Observed reference revision: `debac5f2cd16b5e457888c63eec0e3c0bb86330c`
- License: MIT
- Copyright:
  - Copyright (c) 2009-2026 The Bitcoin Core developers
  - Copyright (c) 2009-2026 Bitcoin Developers

UNFABLE v0 does not vendor Bitcoin Core source code. If that changes, the copied
source must retain the applicable copyright and MIT license notice.

## ICM / Fable Engine Reference

UNFABLE's folder-as-program staging model was informed by a read-only ICM /
Fable Engine reference supplied for this project. The reference shaped:

- numbered stage folders
- compact context contracts
- prompt leaf versus script leaf separation
- deterministic validation
- machine-checkable done conditions

The local ICM reference inspected during bootstrap was not a Git repository and
did not include a discoverable license file. UNFABLE therefore credits the
reference as an influence and does not vendor its private run artifacts. If a
canonical public upstream and license are provided later, this attribution should
be updated with that URL, revision, copyright notice, and license text before
copying source.

## TRIBE v2

TRIBE v2 is credited as contextual prior art for modeling response patterns and
evaluating multimodal signal.

- Upstream: https://github.com/facebookresearch/tribev2
- Observed reference revision: `38b3db073a7fa5bfbfc7fdd894b1a3536e4553e3`
- Observed license: Creative Commons Attribution-NonCommercial 4.0
  International (CC BY-NC 4.0)

UNFABLE v0 does not vendor TRIBE v2 code, weights, datasets, or Meta research
materials. Future integration must respect the non-commercial license and
upstream attribution requirements.

## MiroFish

MiroFish is credited as contextual prior art for local/agentic simulation
interfaces and swarm-style reasoning workflows.

- Primary upstream observed: https://github.com/666ghj/MiroFish
- Observed reference revision: `96096ea0ff42b1a30cbc41a1560b8c91090f9968`
- Related upstream observed: https://github.com/parety/Miro-Fish
- Observed related revision: `985f89f49acbb44ee14d9d680682c741a44eeebe`
- Observed license: GNU Affero General Public License v3.0 (AGPL-3.0)

UNFABLE v0 does not vendor MiroFish source code. Future integration must respect
AGPL-3.0 obligations and keep license boundaries explicit.

## Public Safety

Attribution must not include personal names, local absolute paths, hostnames,
machine identifiers, private transcripts, or private project names.
