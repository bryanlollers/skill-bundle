---
name: ai-integration
description: "Builds features that call a language or other AI model and keep working when its output is wrong, slow or unavailable. Use when adding a model call to an application, when parsing or validating structured model output, when a model feature returns malformed, inconsistent or made-up results, when model calls time out, hit limits or cost too much, or when the user asks to 'add AI to', 'call an LLM from' or 'use the model API in' the product."
---

# AI Integration

## Goal
Make each model call a bounded, validated step whose bad, missing or slow output can't corrupt data or break the feature around it.

## Why
A model returns text that usually looks right, and nothing guarantees its format, its accuracy or its availability. Code that trusts the output fails in production on the one malformed reply, acts on invented values, or runs up cost and latency nobody planned for.

## Model Call Techniques
Check the provider's documentation for the model and SDK version in use, because structured-output support, limits, default timeouts and built-in retries all vary. State anything you couldn't verify.

| Rule | What to do and why |
|---|---|
| Treat output as untrusted input | Parse it, then validate type, range and allowed values against a schema before use. Never run, query or render it unchecked. Use the provider's structured-output mode where it exists, and still validate, because it doesn't guarantee correct values. |
| Define the failure path first | Decide what the user sees when the call fails, is refused or returns invalid output, such as a retry, a default or a manual path. Never store or act on a partial reply. |
| Bound every call | Set a timeout, a maximum output length and a retry limit with backoff. Retry only timeouts, rate limits and server errors, and at most once for invalid output. Make a retried action idempotent. |
| Keep untrusted text out of instructions | User, web and document text can carry instructions. Pass it as clearly delimited data, and give the model only the tools and data the current user may use. Authorize every action it requests in code, and confirm irreversible ones with the user. |
| Send only what's needed | Remove personal and secret data the task doesn't require, and check the provider's retention and training terms first. If they don't fit the data, say so and don't send it. |
| Control cost and volume | Cap input size, calls per user and spend per period. Cache identical requests where answers may repeat. Use a smaller model for simple steps. |
| Pin and log the model | Use a fixed model version and keep prompts in versioned files, not scattered strings. Log the version, prompt version, latency, token counts and outcome, without personal data. |
| Test with fixed cases | Unit tests use a stub that returns valid, malformed, empty, refused and slow replies. Keep a small set of real examples to re-run when the prompt or model changes, and report what wasn't run against a live model. |

For streaming output, tool calls or a request that outlasts a web request, see the provider's documentation for that mode, and keep the same validation on the final result.

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The prompt says to return JSON only." | It will still add prose or break the format sometimes. Validate every reply. |
| "It worked on my ten examples." | Production inputs are stranger and the model changes. Test the bad replies, not only the good ones. |
| "The model is just another API." | Its output is unverified and can be steered by the text it reads, so it needs validation and limited authority. |

## Red Flags
- Model output passed to a query, shell, file path, HTML or an action with no schema check.
- A model call with no timeout, no retry limit or no spend cap, or one that retries on invalid output without limit.
- User or document text placed inside the instruction part of the prompt, or a model given tools the current user couldn't use.
- A floating model name, prompts built inline, or personal data sent without deciding that it should be.
