---
name: design-principles
license: MIT
description: Review, design, or improve frontend interfaces using practical principles for hierarchy, typography, layout, interaction, accessibility, responsive behavior, and motion. Use for UI critique, redesign, polish, or implementation; do not use for backend-only work.
---

# Design Principles

Use this skill to make interfaces clearer, more usable, more accessible, and more coherent. Treat the principles as decision aids, not rigid laws. Preserve the user’s goals, existing brand direction, and technical constraints.

This workflow is portable across Codex, Claude Code, OpenCode, and other AI agents. Use the host’s available file, editing, and browser tools; read references relative to this skill directory. If a required tool is unavailable, provide the supported analysis and state which verification remains unperformed.

## Workflow

Choose the mode from the request:

- **Review:** inspect and report findings without editing the product.
- **Improve:** make the smallest coherent changes in the existing stack and design system.
- **New interface:** establish a visual direction, content hierarchy, states, and implementation plan before building.
- **Handoff/spec:** describe structure, tokens, behavior, states, and acceptance checks for another person or agent.

If the task is new or substantial, write a compact task contract before design work. For a small local fix, infer the contract from the request and state only material assumptions. If only a screenshot is supplied, separate visible findings from behavior that requires runtime inspection. Never claim checks that were not performed.

1. Establish the user, task, platform, viewport, success condition, and constraints.
2. Inspect the existing interface, code, design system, or screenshots when available.
3. Prioritize high-impact issues:
   - information hierarchy and the primary action;
   - layout, spacing, alignment, and responsive behavior;
   - typography, contrast, labels, and scanability;
   - default, hover, focus, pressed, loading, success, empty, error, and disabled states;
   - motion only when it communicates state, hierarchy, continuity, or feedback.
4. Make the smallest coherent set of changes that achieves the goal. Avoid decoration that competes with content or adds interaction cost.
5. Check narrow and wide screens, long labels, missing data, empty/error states, slow loading, keyboard navigation, touch input, visible focus, and reduced-motion preferences.
6. Explain decisions briefly. For reviews, report evidence, impact, and a concrete recommendation. For implementations, summarize changes and verification.

## Quality checks

- Use semantic structure and accessible names, roles, and states.
- Do not communicate meaning through color alone.
- Maintain sufficient text contrast and visible focus.
- Keep common tasks predictable and make the next step clear.
- Prevent avoidable errors and provide recovery, undo, or useful error messages.
- Avoid layout shift, clipped content, inaccessible controls, and hover-only functionality.
- Respect reduced-motion preferences and make animations interruptible where practical.

## Heuristic guardrails

- The 60–30–10 color rule, Golden Ratio, Rule of Thirds, and similar formulas are optional starting points.
- “Don’t make users think” means reduce unnecessary cognitive effort; it does not mean hide useful information.
- Miller’s “7 ± 2” is not a universal working-memory limit. Use grouping, hierarchy, and progressive disclosure.
- Familiar patterns help, but follow platform conventions and actual user needs.
- Personalization, gamification, social features, and motion must serve a clear user goal.

## Reference

Read [references/design-principles.md](references/design-principles.md) when detailed vocabulary, heuristics, or a structured audit is needed.

For accessibility tasks, read [references/accessibility.md](references/accessibility.md). For authoritative sources and maintenance context, consult [references/sources.md](references/sources.md).

## Deliverables and verification

For a review, prioritize findings by user impact. Include the observed evidence or location, affected task, concrete remedy, severity, and a way to verify it. Distinguish blockers from optional visual refinements; omit invented findings when the evidence is insufficient.

For implementation, inspect existing tokens and components before adding new ones. Preserve brand and content constraints. Check the affected flow in a browser when available, including keyboard access, narrow layouts and failure recovery. Use project checks proportional to the change. Report what was verified and what remains untested.

Example finding: “The icon-only Save button has no accessible name in the source. Add an accessible label and verify the name in the accessibility tree.” A screenshot alone cannot establish whether that label exists.

Read [references/task-contract.md](references/task-contract.md) for new screens, redesigns, or unclear requirements. Read [references/quality-rubric.md](references/quality-rubric.md) when deciding whether a result is ready to hand off. Read [references/verification.md](references/verification.md) when a runnable interface can be rendered or operated. See [the original checkout example](examples/checkout-review/README.md) for a before-and-after source example.
