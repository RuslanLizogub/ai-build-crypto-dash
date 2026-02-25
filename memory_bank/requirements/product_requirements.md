# Product Requirements - Crypto Watchlist MVP

## Product Goal
Allow each authenticated user to manage a private list of crypto trading pairs for quick monitoring.

## Primary User Flow
1. User opens the application.
2. If user is new, user creates an account with email/password.
3. Registration automatically authenticates the user and starts a session.
4. User lands on a private dashboard.
5. User sees only their current watchlist.
6. User adds a symbol (for example, `BTC/USDT`, `ETH/USDT`).
7. User removes a symbol from their watchlist.
8. Returning user logs in with email/password and is redirected to the same private dashboard.

## Functional Requirements (MVP)
- Authentication via email/password with registration and login.
- Registration performs automatic login and returns an access token.
- Session/token is required for private dashboard and watchlist APIs.
- Access token only for MVP (no refresh token flow).
- Watchlist data is user-scoped; no cross-user visibility.
- Watchlist operations in MVP:
  - Create watchlist item.
  - Read all watchlist items for current user.
  - Delete watchlist item.
- Symbol format validation: `BASE/QUOTE` uppercase alphanumeric (2-10 chars per side).
- Maximum watchlist size: 50 symbols per user.

## Non-Goals (Current Phase)
- Real-time market prices and charting.
- Advanced filtering/sorting.
- Notifications/alerts.
- Social/shared watchlists.
- Password reset and email verification.
- Refresh token rotation flow.
