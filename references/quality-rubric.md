# Quality rubric

Use this as an acceptance checklist, not as a substitute for user research. Mark each area pass, partial, fail, or not evaluated, and attach evidence. A visually attractive result is not ready when a hard usability or accessibility failure remains.

## Hard gates

- The primary task and next action are understandable.
- Interactive controls have semantic roles, accessible names, visible focus, and usable keyboard behavior.
- Meaning is not conveyed by color, hover, sound, or motion alone.
- Content remains readable and usable at the target widths and zoom levels.
- Loading, empty, error, success, disabled, and recovery states are handled where they apply.
- No change introduces a known data loss path, keyboard trap, clipped essential content, or unusable control.

## Review areas

| Area | Pass when |
| --- | --- |
| Task and hierarchy | The main purpose, order of information, and primary action are clear for the stated user and situation. |
| Content and copy | Labels, instructions, errors, and outcomes are specific, honest, and appropriate to the decision being made. |
| Interaction | Controls behave predictably, provide feedback, prevent accidental repetition, and support recovery. |
| Accessibility | Semantic structure, names, focus, contrast, error associations, reflow, and non-color cues meet the applicable checks in accessibility.md. |
| Responsive behavior | The composition remains usable at representative narrow and wide sizes with realistic content. |
| Visual system | Type, spacing, color roles, surfaces, and states form a coherent system and preserve existing approved tokens. |
| Motion | Every animation has a task-related purpose, can be interrupted where practical, and has a reduced-motion path. |
| Performance and resilience | The change avoids unnecessary work, layout shift, blocking effects, and fragile assumptions about network or data. |
| Verification | The report names the exact views, states, tools, and environments checked, plus what remains untested. |

Do not convert the rows into a numeric score unless the project needs one. A failed hard gate outweighs polish in another area.
