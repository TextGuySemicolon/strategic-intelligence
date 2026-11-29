# Manual web-chat adapter

Use this when the strategist, evidence provider, or challenger is a person pasting into a web chat. Nothing is automated. The files in the investigation folder are still the record. This adapter is optional. The method and the portability test do not require a web-chat product.

## Consult mode by hand

For an ordinary consult (`core/CONSULT.md`), open one chat per topic, paste the text between the markers in `core/prompts/consult.md`, then the redacted question and context. Answer `NEED_INFO` requests in the same chat. Nothing is filed. The rest of this page is for investigations.

## Before you paste

- Build the prompt from `core/prompts/` for the role you are filling.
- Paste the question from `question.md`. Do not tidy that stored wording. The recommendation may restate it faithfully.
- Paste only the files that role is allowed to see. The evidence provider gets requests and allowed sources, not a draft recommendation.
- Strip credentials, session ids, phone numbers, and email addresses before they leave your machine.
- Do not paste authentication files, cookie dumps, or private records you have not redacted.

## One role per paste

1. New chat for the strategist. Paste the strategist prompt, the question, and (from round 2 on) the evidence index. Save the reply unchanged as `requests/…` or `recommendation.md`.
2. New chat, or a clearly separated turn, for the evidence provider. Paste only the evidence prompt, the request, and the allowed sources. Save each item under `evidence/`.
3. Run the coverage check yourself from `core/coverage-check.md` and write `coverage-check.md`. The web chat does not replace that file.
4. If the tier includes a challenge, a new paste with the challenger prompt. Save it under `challenges/`. Do not ask the chat to merge the challenge into a consensus.
5. Bring the packet to the human approver. The chat does not decide.

If the product answers in a role it was not given, discard that part and re-paste the role prompt. Do not file a recommendation that the evidence provider invented.

## Resume

Web chats are not a portable session. Copy any redacted transcript slice into `transcript/` as you go. To continue later, open a new chat and paste the current files listed in `orchestration/RESUME.md`. Do not depend on the chat product still having the thread.

## What you copy back

Copy the role output into the investigation verbatim. If you need to say something as the person moving the text, write `relay-note.md`. That note is not the recommendation and not the decision.
