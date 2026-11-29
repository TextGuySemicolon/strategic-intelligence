---
method_version: 0.2.0
title: Consult mode
---

# Consult mode

Consult mode is the default way to get a second model's reasoning on a strategic question. It automates what an operator does by hand when they paste an assistant's work into another chat and ask "what do you think?".

One assistant (the **harness**) holds the tools, memory, and context. A second model (the **consultant**) reasons. The human decides. Nothing here is an investigation: no evidence rounds, evidence packs, challenge records, coverage checks, or decision records. When a question genuinely needs those, escalate to the full method ([METHOD.md](METHOD.md), [activation-rubric.md](activation-rubric.md)).

## Flow

1. **Send.** Give the consultant the question in the human's words, the context that matters, and any draft answer you already have. Use [prompts/consult.md](prompts/consult.md). Redact first (below).
2. **Let it reason.** Do not steer toward your own answer. If you include your draft, say it is a draft to evaluate.
3. **Answer info requests.** A reply that starts with the line `NEED_INFO` lists what the consultant wants. Fetch it with your tools and memory, then send it back **in the same conversation**. Say where each item came from. Say plainly when you could not find something. Do not invent a fill.
4. **Challenge only for a reason.** Push back once when one of these is true:
   - the reply rests on a fact you know is wrong or out of date;
   - it missed context you hold that would likely change the answer;
   - it conflicts with the human's stated goal or constraints;
   - it recommends something costly or hard to undo without saying so.

   Name the specific point. Do not challenge style or to look thorough. If you still disagree after its reply, tell the human both views. Do not force a consensus.
5. **Return.** Give the human the consultant's recommendation in its own words, plus its reasoning. You may shorten the reasoning; mark it as a summary. Say whether you challenged and what changed. Your relay is not approval. The human decides.
6. **Continue.** Follow-ups on the same topic go into the same conversation. A new topic starts a new one.

## Session continuity

Keep one conversation per topic. Prefer the product's own resume (for example a session id). Also keep a small local transcript **outside any public repository**. If the live session is gone, replay the transcript into a new session and carry on. Session ids and transcripts are local working state. They are not records and are never committed here.

## Redaction

Before anything leaves the harness, replace client, partner, and person names, phone numbers, email addresses, and specific quote or deal amounts with placeholders such as `[CLIENT-A]`, `[PERSON-1]`, `[AMOUNT]`. Ranges or ratios are fine when the point needs scale ("mid four figures", "about 20% above list"). Never send credentials or tokens. The method's redaction rules ([METHOD.md](METHOD.md), "Redaction and secrets") still apply when you escalate.

## Escalate to the full method

Escalate, with the human's agreement, when any of these holds:

- the choice is costly or hard to undo, or the downside is large against an ordinary week;
- the facts conflict or an option has no records, and that conflict decides the answer;
- the consultant replies with `ESCALATE` and a reason you agree with;
- the human asks for a full deliberation.

Hand the consult transcript to the investigation as context. The full method's rules then apply as written. This file does not restate them.

## Improve it

Keep consult mode small. Note what worked and what did not in [../improvements/consult-lessons.md](../improvements/consult-lessons.md). Change the prompt or this file by pull request.
