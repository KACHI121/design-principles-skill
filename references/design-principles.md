# Design Principles Reference

Use this reference when a task needs detailed design vocabulary or a structured audit. These are heuristics; apply them according to user goals, platform conventions, content, and evidence.

## Typography

- Establish hierarchy with size, weight, spacing, and contrast.
- Prefer readable type, comfortable line length, clear letterforms, and adequate leading.
- Use left alignment for most long-form text in left-to-right languages.
- Use centered text mainly for headings and short content.
- Use justified text cautiously on screens because uneven word spacing can reduce readability.
- Pair typefaces through contrast and harmony; normally limit the system to two or three families.
- Keep type, color, spacing, and component treatment consistent.
- Meet accessibility contrast requirements and never rely on color alone.
- Match type choices to the product’s purpose and tone.
- Kerning is spacing between specific letter pairs; tracking is overall letter spacing; leading is line spacing; x-height is the height of lowercase forms; tabular numbers share equal widths; widows and orphans are isolated lines at the beginning or end of a text block.

## Layout and composition

- Use meaningful whitespace to separate groups and reduce visual noise.
- Use alignment and grids to create order.
- Give each screen or task a clear focal point.
- Create rhythm through repeated spacing, sizing, and visual patterns.
- Design content-first layouts that work at narrow and wide widths.
- Preserve safe areas on mobile devices.
- Prevent cumulative layout shift by reserving space for asynchronous content.
- Use the Golden Ratio and Rule of Thirds only as optional composition aids.
- Favor flat visual styles when they improve clarity, but retain depth when it communicates hierarchy, containment, or interaction.

## Interaction and UX

- Make the primary action visually and semantically clear.
- Use familiar affordances and predictable labels, behaviors, and outcomes.
- Organize information to improve discoverability.
- Reduce cognitive load and use progressive disclosure for secondary detail.
- Support recognition over recall.
- Prefer established, tested patterns before inventing new ones.
- Use larger touch targets and adequate spacing for touch input.
- Prioritize controls according to frequency, importance, and context.
- Use comboboxes and other complex controls only when they improve selection or search.
- Use optimistic updates when success is likely and failures can be recovered from clearly.
- Provide immediate, meaningful feedback for user actions.
- Include loading, empty, success, and error states.
- Prevent mistakes; confirm high-cost destructive actions and provide undo when practical.
- Make preferences visible, understandable, and easy to change or reset.
- Use personalization, gamification, and social features only when they serve a clear user need and respect privacy.

## Accessibility and inclusion

- Use semantic HTML or equivalent semantic UI structure.
- Support keyboard access for every interactive task.
- Provide visible focus states and accessible names.
- Expose appropriate roles, states, and announcements to assistive technology.
- Do not depend on color, sound, hover, or motion as the only way to convey meaning.
- Support zoom, reflow, readable text, and different input methods.
- Write errors that identify the problem and explain recovery.
- Test with long text, missing values, localization, touch input, and reduced-motion preferences.

## Motion

Use motion when it clarifies a state change, preserves spatial context, directs attention, or provides meaningful feedback.

- Squash and stretch
- Anticipation and wind-up
- Staging and focus
- Pose-to-pose animation
- Follow-through
- Slow in and slow out
- Motion in arcs
- Secondary action
- Snappy timing
- Exaggerated feedback
- Solid drawing and spatial consistency
- Overall appeal
- Origin-aware animation
- Staggered animation
- Interruptible animation
- Shared-element transitions

Motion should have a clear purpose, appropriate duration, consistent easing, and a reduced-motion alternative. Avoid animating high-frequency data, keyboard actions, or decoration that adds no meaning.

## UX laws and heuristics

- **Aesthetic-Usability Effect:** Attractive interfaces may feel easier to use, but polish cannot replace usability.
- **Chunking:** Group related information into meaningful units.
- **Doherty Threshold:** Keep responses fast enough to preserve engagement; approximately 400 ms is a commonly cited target.
- **Fitts’s Law:** Larger and closer targets are generally easier to acquire.
- **Hick’s Law:** More and more complex choices generally take longer to decide among.
- **Jakob’s Law:** Familiar interaction patterns reduce relearning.
- **Law of Common Region:** A shared boundary makes elements appear related.
- **Law of Proximity:** Nearby elements are generally perceived as related.
- **Law of Prägnanz:** People tend to interpret ambiguous forms as simple structures.
- **Law of Similarity:** Similar-looking elements are perceived as belonging together.
- **Law of Uniform Connectedness:** Visually connected elements appear more related.
- **Mental Models:** Interfaces are easier to use when they match or explain users’ expectations.
- **Occam’s Razor:** Prefer the explanation with fewer assumptions when competing explanations fit equally well.
- **Peak-End Rule:** The most intense moment and the ending can disproportionately shape an overall evaluation.
- **Postel’s Law:** Accept reasonable input variation and provide clear output while preserving validation and data integrity.
- **Tesler’s Law:** Some complexity is unavoidable; good design decides where it belongs.
- **Von Restorff Effect:** A distinct item is more likely to be remembered.
- **Selective Attention:** Users focus on stimuli relevant to their current goals.

Do not apply these laws mechanically. Validate them against research, analytics, usability testing, accessibility needs, and platform conventions.

## Review checklist

### Content and hierarchy

- Can a user identify the screen’s purpose within a few seconds?
- Is the primary action obvious?
- Are headings, labels, and supporting details ordered by importance?
- Can users scan the content without reading every word?

### Layout and visual system

- Are spacing, alignment, grids, and component styles consistent?
- Is whitespace separating meaningful groups?
- Does the design remain usable with long text and missing data?
- Does the layout avoid clipping and cumulative layout shift?

### Interaction

- Does every action provide a clear response?
- Are hover, focus, pressed, disabled, loading, success, empty, and error states covered?
- Can users recover from mistakes?
- Are touch targets large and separated enough?

### Accessibility and motion

- Can the entire task be completed with a keyboard?
- Is focus visible and logical?
- Are controls named correctly for assistive technology?
- Is meaning available without color, hover, sound, or motion?
- Does each animation explain or reinforce something?
- Can motion be interrupted, and is there a reduced-motion alternative?
