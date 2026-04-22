Generate a conventional commit message for the staged changes.

Run `git diff --staged` to inspect what is staged. Then write a commit message following the Conventional Commits specification:

- Format: `<type>(<scope>): <description>`
- Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`
- Subject line ≤ 72 characters
- Add a body only when the change needs explanation beyond the subject

Output only the final commit message. Then ask whether to run `git commit -m "<message>"`.
