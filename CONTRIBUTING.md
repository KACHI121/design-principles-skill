# Contributing

Thank you for improving Design Principles.

## What belongs here

Good contributions make the skill more useful for real interface work. Examples include:

- clearer, more accurate guidance;
- accessibility, responsive-design, or interaction improvements;
- focused references that prevent repeated mistakes;
- corrections to terminology, examples, or documentation.

Keep the skill vendor-neutral where possible. Codex-specific UI metadata belongs in agents/openai.yaml; the core workflow belongs in SKILL.md.

## Before opening a pull request

1. Keep SKILL.md concise and move detailed material into references/ when appropriate.
2. Check that the skill description accurately explains when it should activate.
3. Remove secrets, private information, and unlicensed third-party material.
4. Run the repository packaging checks (Python 3.10+):

   python3 scripts/validate.py

5. Follow evals/README.md to test realistic requests and describe actual results in the pull request. Include an out-of-scope prompt when changing activation guidance.

## Pull requests

Use a clear title and explain:

- what changed;
- why it changed;
- how it was validated;
- whether the change affects compatibility with other Agent Skills hosts.

Small, focused pull requests are easier to review.
