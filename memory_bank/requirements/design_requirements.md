# UI Design Requirements (Discovery Draft)

## Screen Scope
- `Desktop - Login`
- `Desktop - Register`
- `Desktop - Main` dashboard for authenticated user
- Product domain: crypto watchlist management (not trading execution).

## Visual Direction (Requested)
- Theme: modern dark mode (`Deep Space`).
- Accent color: `Neon Cyan`.
- Shape language: rounded corners `16px`.
- Layout style: Bento Grid composition.
- Surface style: Glassmorphism 2.0 for selected cards/panels.
- Interaction style: meaningful micro-interactions for key actions.

## Design System / Build Constraints
- Component style reference: Shadcn UI v4 patterns.
- Use Auto Layout for all containers and component groups.
- Layer naming must be semantic and predictable (for example: `Header`, `Hero`, `Cards`).
- No lorem ipsum; use realistic crypto watchlist-oriented data.

## Product-Driven Content Blocks (From Existing Requirements)
- Auth entry points: register/login.
- Private dashboard state after authentication.
- Watchlist list view (user-specific symbols only).
- Add symbol action (`POST /watchlist`).
- Delete symbol action (`DELETE /watchlist/{id}`).
- Constraints messaging:
  - max 50 symbols per user
  - duplicate symbol conflict

## Notes
- Token model is access-token only in MVP (no refresh token UX in this phase).
- Password reset and email verification are out of scope for this phase.
