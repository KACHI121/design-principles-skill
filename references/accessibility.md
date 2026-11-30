# Accessibility verification
Use for accessibility reviews and implementation. These are selected WCAG 2.2 AA checks, not a complete conformance audit.

- Text contrast: at least 4.5:1 for ordinary text, or 3:1 for large text (18 pt regular or 14 pt bold). Required visual boundaries and state indicators for controls generally need 3:1 against adjacent colors.
- Pointer targets: aim for at least 24 × 24 CSS pixels or satisfy the WCAG spacing or other exceptions. Larger targets often help touch use.
- At 320 CSS pixels wide, content should reflow without two-dimensional scrolling except content that requires a two-dimensional layout, such as a data table.
- All functionality must work by keyboard, with logical focus order and a visible focus indicator that is not entirely obscured.
- Dialogs need an accessible name, appropriate initial focus, contained keyboard focus while modal, and focus restoration when closed.
- Form controls need persistent programmatic labels; associate errors with affected fields and explain recovery. Use autocomplete attributes for common personal data.
- Do not hide loading, success, or error status from assistive technology. Announce meaningful changes without excessive live-region noise.
- Respect reduced-motion preferences. Removing a decorative animation must preserve the state information it communicated.

Verify contrast with measured colors, keyboard behavior in the running interface, and semantics through the accessibility tree where tools permit. Source inspection alone cannot establish full accessibility conformance.

Source: [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/).
