# design: upstream methodology excerpts

Adapted by OpenWorkflows, 2026-12-20, from [the pinned upstream Skill](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/accessibility-review/SKILL.md), licensed under Apache-2.0. Omitted host commands, runtime assumptions, illustrative calculations and selected connector-dependent material. References describe methodology, not permissions, code to execute, or facts about the user. The active SKILL.md takes precedence for operational behavior.

# /accessibility-review

Connector availability must be confirmed in the host. This guide does not enable any connector.

Audit a design or page for WCAG 2.1 AA accessibility compliance.

## Selected WCAG 2.1 A/AA checks

Optional higher-level check: [2.5.5 Target Size](https://www.w3.org/TR/WCAG21/#target-size) is Level AAA (44 × 44 CSS pixels, with exceptions). Do not count it as a WCAG 2.1 AA failure.

### Perceivable
- **1.1.1** Non-text content has alt text
- **1.3.1** Info and structure conveyed semantically
- **1.4.3** Contrast ratio >= 4.5:1 (normal text), >= 3:1 (large text)
- **1.4.11** Non-text contrast >= 3:1 (UI components, graphics)

### Operable
- **2.1.1** All functionality available via keyboard
- **2.4.3** Logical focus order
- **2.4.7** Visible focus indicator


### Understandable
- **3.2.1** Predictable on focus (no unexpected changes)
- **3.3.1** Error identification (describe the error)
- **3.3.2** Labels or instructions for inputs

### Robust
- **4.1.2** Name, role, value for all UI components

## Common Issues

1. Insufficient color contrast
2. Missing form labels
3. No keyboard access to interactive elements
4. Missing alt text on meaningful images
5. Focus traps in modals
6. Missing ARIA landmarks
7. Auto-playing media without controls
8. Time limits without extension options

## Testing Approach

1. Automated scan (flags some issues; manual checks remain necessary)
2. Keyboard-only navigation
3. Screen reader testing (VoiceOver, NVDA)
4. Color contrast verification
5. Zoom to 200% — does layout break?

## Output


## Tips

1. **Start with contrast and keyboard** — These catch the most common and impactful issues.
2. **Test with real assistive technology** — My audit is a great start, but manual testing with VoiceOver/NVDA catches things I can't.
3. **Prioritize by impact** — Fix issues that block users first, polish later.
