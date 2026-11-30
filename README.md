# Design Principles Skill

A public-ready Codex skill for reviewing, designing, and improving web or app interfaces using practical principles for hierarchy, typography, layout, interaction, accessibility, responsive behavior, and motion.

## Contents

~~~
design-principles/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   └── design-principles.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
└── SECURITY.md
~~~

## Validate locally

From this directory, run the skill validator supplied with Codex:

~~~
python3 /path/to/skill-creator/scripts/quick_validate.py .
~~~

The validator checks structure, frontmatter, naming, and unfinished placeholders. It does not replace testing the skill against realistic interface requests.

## Install locally

Copy the design-principles folder into your Codex skills directory, usually:

~~~
~/.codex/skills/
~~~

Then invoke it explicitly with:

~~~
$design-principles
~~~

It is also configured for implicit discovery when a request clearly involves UI or UX design work.

## Compatibility

The portable core is SKILL.md plus the references directory. Codex uses agents/openai.yaml for optional UI metadata. Other Agent Skills hosts may use the same SKILL.md while ignoring that file, or may need the instructions copied into their own instruction file.

## License

This project is released under the MIT License. See LICENSE for the full text. Contributions are also expected to be compatible with that license.

## Publish on GitHub

1. Check that all source material, images, examples, and assets are yours or properly licensed.
2. Validate, then commit and push:

~~~
git init
git add .
git commit -m "Create design principles skill"
git branch -M main
git remote add origin https://github.com/KACHI121/design-principles-skill.git
git push -u origin main
~~~

Keep the repository focused. Add scripts or assets only when they directly support the workflow.

## Test prompts

- “Review this dashboard and identify the three highest-impact UX problems.”
- “Improve this form for keyboard users, mobile users, and error recovery.”
- “Redesign this landing page while preserving the existing brand and content.”
- “Audit this animation and remove motion that does not communicate meaning.”

When the skill produces weak results, add a narrow rule or focused reference section based on the observed failure rather than broad rules for every interface.
