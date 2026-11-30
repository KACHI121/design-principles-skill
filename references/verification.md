# Render and interaction verification

Use this guide when the agent can run or inspect a real interface. Adapt the tools to the host and project; the workflow does not require a particular framework or browser.

## Default loop

1. Record the starting revision, route, data state, viewport, and relevant project checks.
2. Render the affected flow at a narrow phone width, a typical desktop width, and a wider layout. Use the project's supported breakpoints; use 320, 768, and 1280 CSS pixels as a fallback.
3. Complete the primary task with the keyboard alone. Check order, visible focus, labels, escape behavior, and focus restoration for overlays.
4. Repeat the important pointer or touch actions. Check target size, spacing, hover independence, disabled behavior, and accidental double submission.
5. Trigger each applicable loading, empty, long-content, validation-error, server-error, success, offline, and permission state.
6. Test reduced motion when the interface animates. Confirm that removing motion does not remove meaning or feedback.
7. Capture screenshots or an equivalent trace only when they support a claim. Identify the viewport, browser or tool, data state, and revision.
8. Run the project's relevant lint, type, unit, integration, or accessibility checks. Report failures instead of silently working around them.

## When tools are unavailable

Perform the source-level checks that are possible, then state the exact runtime checks that were not performed. A screenshot cannot prove keyboard behavior, accessible names, focus management, responsive reflow, or live error announcements. Do not call a source inspection a browser test.

## Evidence format

For each claim, record:

- observation and location;
- tool or method used;
- environment and state;
- result;
- remaining limitation.
