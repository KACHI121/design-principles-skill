# Design Principles Skill

An Agent Skills workflow by Wallace Kachingwe for reviewing and improving UI/UX, typography, layout, accessibility, responsive behavior, and motion.

Designed for use with Codex, Claude Code, OpenCode, and any other AI agent that supports the Agent Skills format. Agents without native skills support can use the Markdown instructions as task context and read the linked references as needed.

## Use it

- Review an interface with prioritized, evidence-based findings.
- Implement scoped improvements while preserving the existing brand and components.
- Check accessible interactions, responsive layouts, error recovery, and purposeful motion.

Example: “Use design-principles to review this checkout. Give me the three highest-impact problems with concrete fixes.”

Example: “Use design-principles to improve this settings form. Preserve its colors and handle loading, success, and failed saves.”

## Install

Clone into a folder named **design-principles** so the installed directory matches the skill manifest:

~~~bash
git clone https://github.com/KACHI121/design-principles-skill.git design-principles
~~~

Place that folder in the skill discovery directory supported by your agent. Follow your host’s current installation documentation; discovery paths and invocation syntax vary. For a host supporting the shared .agents/skills directory:

~~~bash
git clone https://github.com/KACHI121/design-principles-skill.git .agents/skills/design-principles
~~~

In Codex, explicitly request $design-principles. Hosts supporting automatic discovery can select it from its name and description. The portable core is SKILL.md and references/. The agents/openai.yaml file supplies optional Codex UI metadata. See the compatibility matrix below for tested hosts and known limits.

#### Codex activation

After installing, start a new Codex session in the target project. Type `/skills` and select **Design Principles** from the skill picker. On Codex surfaces where the slash menu exposes skills directly, type `/` and search for **Design Principles**.

You can also activate it explicitly with `$design-principles`. A public `SKILL.md` cannot define an arbitrary `/design-principles` command; the slash menu and its available commands are controlled by Codex. The `agents/openai.yaml` file supplies the display name and default prompt used by supported Codex surfaces.

No runtime dependencies or credentials are required to read the skill. Actual browser checks and code changes use the tools available in your agent environment.

### Other agents

Claude Code users can install this repository into .claude/skills/design-principles. OpenCode users can install into .opencode/skills/design-principles. Keep SKILL.md and references/ together; no conversion of the core instructions is required for these skill directories. See the current [Claude Code skills documentation](https://code.claude.com/docs/en/skills) and [OpenCode skills documentation](https://opencode.ai/docs/skills).

For an agent without skill discovery, ask: “Read SKILL.md in this repository, follow its design workflow for this task, and read the relevant linked references.” It needs access to the files or their contents. Available tools and model capabilities determine which verification steps it can perform.

## Compatibility

The skill uses the shared Agent Skills layout: a SKILL.md file with relative references. The table separates observed behavior from format-level expectations.

| Host | Version tested | Status | Install location |
| --- | --- | --- | --- |
| Codex | Codex desktop session, 2026-11-30 | Case 1 passed in this session; standalone CLI not available in the test environment | .agents/skills/design-principles or host-supported skills directory |
| OpenCode | 1.19.6 | Case 1 passed; review-only run made no repository changes | .opencode/skills/design-principles |
| Claude Code | Not installed in the test environment | Not behaviorally tested; expected to load the standard SKILL.md layout | .claude/skills/design-principles |
| Other Agent Skills hosts | Not tested | Use the host's documented discovery path; no behavioral result is claimed | Host-specific skills directory |

See [the recorded evaluation](evals/results/2026-11-30.md) for the prompts, checks, and limits. Compatibility means the files can be discovered and read; it does not certify that every host produces identical recommendations or performs the same browser and accessibility checks.

## Repository contents

| Path | Purpose |
| --- | --- |
| SKILL.md | Activation, workflow, output expectations |
| references/ | Design heuristics, accessibility checks, sources |
| examples/ | Original before-and-after source fixture |
| agents/openai.yaml | Codex UI metadata |
| evals/ | Behavioral test prompts, expectations, and evaluation procedure |
| evals/results/ | Dated records of evaluations actually run |
| scripts/validate.py | Dependency-free packaging checks |
| .github/workflows/validate.yml | Packaging checks on pushes and pull requests |

## Validate and evaluate

~~~bash
python3 scripts/validate.py
~~~

Python 3.10 or newer is required for this contributor check. It checks manifest basics, linked references, license attribution, and evaluation inputs. It is not a complete YAML parser or an official conformance certification.

Follow [the evaluation procedure](evals/README.md) to compare behavior with and without the skill. Packaging checks do not prove that an agent follows the workflow or that an interface meets WCAG. Report only checks actually performed.

## Contribute and maintain

See [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md). Propose focused improvements with a realistic example and validation evidence. See [sources](references/sources.md) for the standards used to maintain this skill.

## Releases

The first public release is [v1.0.0](https://github.com/KACHI121/design-principles-skill/releases/tag/v1.0.0). GitHub also provides source archives for the tag; install the repository into the host-specific directory described above.

## License

[MIT](LICENSE) · Copyright (c) 2026 Wallace Kachingwe.
