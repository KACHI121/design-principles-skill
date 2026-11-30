---
name: design-principles
description: Review, design, or improve frontend interfaces using practical principles for hierarchy, typography, layout, interaction, accessibility, responsive behavior, and motion. Use for UI critique, redesign, polish, or implementation; do not use for backend-only work.
---

# Design Principles

Use this skill to make interfaces clearer, more usable, more accessible, and more coherent. Treat the principles as decision aids, not rigid laws. Preserve the user’s goals, existing brand direction, and technical constraints.

## Workflow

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
