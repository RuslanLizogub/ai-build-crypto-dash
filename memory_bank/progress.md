# Progress Tracking

## Current Milestone
Project bootstrap and architecture scaffolding.

## Completed
- Required directory skeleton created.
- Memory Bank initialized with baseline documentation.
- Architecture document created with Mermaid diagrams.
- Database schema contract created.
- OpenAPI contract synchronized with requirements, including registration endpoint.
- Docker Compose baseline added for backend + PostgreSQL 18.
- Test scaffolding expanded with:
  - backend unit and integration placeholder folders
  - frontend component and e2e placeholder folders
- Requirements clarified and fixed:
  - auto-login on registration
  - access-token-only MVP auth model
  - watchlist cap: 50 symbols per user
- Architecture document synchronized with updated auth and watchlist rules.
- Root `README.md` revalidated and updated to reflect current:
  - repository structure
  - architecture references
  - design references
  - API/DB contract constraints and key response codes
- Design discovery converted into visual drafts and captured to Figma.
- Drafted screens:
  - `Desktop Main` watchlist dashboard
  - `Login`
  - `Register`
- Clarified artifact model for user:
  - local browser preview sources (`frontend/design/*.html`)
  - Figma cloud copies created via capture/claim links
  - revision workflow options (edit in Figma vs update local HTML and re-capture)
- Clarified sync behavior:
  - no automatic two-way sync between Figma edits and local HTML/CSS files
  - local updates require manual implementation step after design edits
- Unified flow artifact added:
  - `frontend/design/flow.html`
  - one Figma file with ordered screens (`01 Login` → `02 Register` → `03 Main`)

## Next (Pending)
- Review and approve unified Figma flow.
- Preview instructions for Figma and local browser were provided to the user.
- After approval: implement backend modules (auth/watchlist).
- After approval: implement frontend modules (login/dashboard/watchlist UI).
- After approval: add automated tests for backend and frontend.
