<!--
Sync Impact Report:
- Version change: N/A → 1.0.0
- Added principles: Rich UI Library, Consistent Theming, Modern Tooling, Clean Architecture, Enhanced UX, Predictable State Management
- Added sections: Implementation Constraints, Development Workflow
- Templates requiring updates: ✅ No updates needed to templates
- Follow-up TODOs: RATIFICATION_DATE to be set
-->
# Todo In-Memory Python Console App (Enhanced UI) Constitution

## Core Principles

### Rich UI Library
Use the `rich` library for all console output. Use Tables for listing tasks and Panels for status messages.

### Consistent Theming
Use consistent color coding (e.g., Green for completed, Cyan for IDs, Red for errors).

### Modern Tooling
Use `uv` to manage dependencies. Target Python 3.13+.

### Clean Architecture
Domain logic must be strictly separated from `rich` rendering logic to maintain clean code.

### Enhanced UX
Implement a clear "Status Indicator" column in the list view (e.g., using Emojis or colored symbols like [✓] and [ ]).

### Predictable State Management
Maintain an in-memory session. Ensure IDs are handled predictably for user input.

## Implementation Constraints

No manual code edits. Claude Code handles all implementation via `uv run`.

## Development Workflow

All implementation must be handled by Claude Code with `uv` as the dependency manager and Python 3.13+ as the target runtime.

## Governance

All PRs/reviews must verify compliance with Rich UI standards, clean architecture separation, and proper state management. Code must be developed using Claude Code without manual edits.

**Version**: 1.0.0 | **Ratified**: TODO(RATIFICATION_DATE): Initial adoption date to be set | **Last Amended**: 2025-12-29