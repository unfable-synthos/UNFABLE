# Current OpenAI Guidance For UNFABLE

Fetched from official OpenAI docs on 2026-06-13.

## Codex Instructions

Codex reads `AGENTS.md` files before work. Guidance is layered from global scope
to project scope, then down to the current directory, with closer files taking
precedence. Empty files are skipped, and the combined project-doc size has a
default limit of 32 KiB.

UNFABLE decision:

- Keep root `AGENTS.md` compact.
- Put durable details in routed docs and stage contracts.
- Add nested `AGENTS.md` only when a subtree needs different rules.

Source: https://developers.openai.com/codex/guides/agents-md

## Prompts As Application Code

OpenAI guidance says to treat prompts as application code. For new work, do not
create reusable prompt objects. Keep production prompts in code-managed,
versioned helpers, pass generated messages directly to the Responses API through
`input` and `instructions`, and cover prompt changes with tests, fixtures, and
evaluation checks.

The docs also state that reusable prompt object creation is being de-emphasized
beginning 2026-06-03 and `v1/prompts` is scheduled to shut down on 2026-11-30.

UNFABLE decision:

- Store prompt contracts, schemas, and eval fixtures in Git.
- Review prompt changes in the same PR as behavior changes.
- Avoid designing around hosted reusable prompt objects.

Source: https://developers.openai.com/api/docs/guides/prompting#prompts-in-your-application

## GPT-5.5 And Responses API

The latest model guide identifies `gpt-5.5` as the current latest model. It
recommends treating GPT-5.5 as a new model family to tune for, starting with the
smallest prompt that preserves the product contract and then tuning reasoning
effort, verbosity, tool descriptions, and output format against representative
examples.

The same guide recommends the Responses API for reasoning, tool-calling, and
multi-turn use cases. It also recommends Structured Outputs instead of describing
schemas only in prompts, prompt caching with stable content first, and deliberate
state handling.

UNFABLE decision:

- Default future OpenAI runtime work to Responses API with `gpt-5.5`.
- Use `reasoning.effort` intentionally instead of burying effort in prose.
- Use `text.format` JSON schemas for structured outputs.
- Keep stable context first and run-specific context later for cacheability.
- Make state strategy explicit: `previous_response_id`, manual item replay, or
  stateless `store: false` with encrypted reasoning where needed.

Source: https://developers.openai.com/api/docs/guides/latest-model

## Responses API For New Projects

OpenAI recommends Responses for all new projects. Responses uses typed output
items, supports built-in tools, supports multimodal input, and provides state
options including `previous_response_id` and conversation objects. For simple
text, SDKs expose an `output_text` helper. For structured outputs, Responses
uses `text.format` rather than Chat Completions `response_format`.

UNFABLE decision:

- Do not build a new Chat Completions-first runtime.
- Teach the harness to inspect typed output items, not just final text.
- Make storage and data retention choices visible in config and docs.

Source: https://developers.openai.com/api/docs/guides/migrate-to-responses

## Agents SDK Boundary

OpenAI positions the Agents SDK for applications that own orchestration, tool
execution, approvals, and state. If one model call plus tools and
application-owned logic is enough, use Responses API directly.

UNFABLE decision:

- Start simple with filesystem stages and Responses-oriented contracts.
- Consider the Agents SDK only when UNFABLE owns runtime orchestration, tool
  execution, approvals, tracing, and state beyond a single call.

Source: https://developers.openai.com/api/docs/guides/agents
