# Security

This repository is public. Git history keeps what was pushed. Treat every commit as permanent.

## What must stay out

- Passwords, tokens, API keys, cookies, private keys, and `.env` values.
- Authentication files and live session identifiers. A vendor session id belongs in a gitignored `state.local.md` on the machine that created it.
- Phone numbers, email addresses, and other personal contact details.
- Unredacted private business records. Those belong in a private records repository. See `records-template/`.

The Codex CLI adapter unsets API-key environment variables before it starts, and it does not read or print authentication files. Signing in happens outside this repository, through the product's own login.

## Redaction

Write records in a form you would be willing to show to a collaborator on the private records repository. Remove credentials and contact details first. Replace a private individual's name with a role when the name is not required to understand the decision. Keep unredacted working copies outside git.

Changing the redaction rules is a material change. See `GOVERNANCE.md`.

## If something sensitive is pushed

Rotate or revoke the credential. Removing it in a later commit leaves it in history. Rewriting published history is a maintainer decision and still may not erase every copy.

## Reporting

Do not open a public issue that contains a secret or a private record. Contact the repository maintainers through a private channel and describe the commit without repeating the secret.
