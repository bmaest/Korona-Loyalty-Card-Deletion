# Korona Loyalty Card Purger

This Python script uses the Korona API to delete all loyalty cards associated with a given account. Korona Studio does not offer native support for bulk loyalty card deletion, so this tool fills that gap with a simple, scriptable solution.

## 🔧 Features

- Authenticates using Korona API credentials (client ID, username, password)
- Fetches all loyalty cards via `getLoyaltyCards`
- Extracts loyalty number, points, and stamps
- Sends structured JSON payloads to `deleteLoyaltyCards` endpoint
- Logs progress and errors for auditability

## 🚀 Usage
python deleteLoyaltyCards.py
