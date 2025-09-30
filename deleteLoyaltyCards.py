import requests
from requests.auth import HTTPBasicAuth

# Configuration
DOMAIN_ROOT = "https://185.koronacloud.com"
BASE_PATH = "/web/api/v3"
ACCOUNT_ID = ""
USERNAME = ""
PASSWORD = ""

# Endpoints
GET_CARDS_URL = f"{DOMAIN_ROOT}{BASE_PATH}/accounts/{ACCOUNT_ID}/loyaltyCards"
DELETE_CARDS_URL = f"{DOMAIN_ROOT}{BASE_PATH}/accounts/{ACCOUNT_ID}/loyaltyCards"

def get_loyalty_cards():
    cards = []
    next_url = GET_CARDS_URL

    while next_url:
        response = requests.get(next_url, auth=HTTPBasicAuth(USERNAME, PASSWORD))
        print(f"Fetching: {next_url} → Status: {response.status_code}")
        response.raise_for_status()

        try:
            data = response.json()
        except requests.exceptions.JSONDecodeError:
            print("Failed to parse JSON. Raw response:")
            print(response.text)
            raise

        for card in data.get("results", []):
            number = card.get("number")
            bonus_points = card.get("bonusPoints", 0)
            stamps = card.get("stamps", 0)

            if number is not None:
                cards.append({
                    "number": number,
                    "bonusPoints": bonus_points,
                    "stamps": stamps
                })

        next_path = data.get("links", {}).get("next")
        next_url = f"{DOMAIN_ROOT}{next_path}" if next_path else None

    return cards

def delete_loyalty_cards_batch(batch):
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    response = requests.request(
        method="DELETE",
        url=DELETE_CARDS_URL,
        json=batch,
        headers=headers,
        auth=HTTPBasicAuth(USERNAME, PASSWORD)
    )

    print(f"Deleting batch of {len(batch)} cards → Status: {response.status_code}")
    if response.status_code != 200:
        print("Raw response:\n", response.text)
        response.raise_for_status()

    try:
        results = response.json()
    except requests.exceptions.JSONDecodeError:
        print("Failed to parse deletion response. Raw response:")
        print(response.text)
        raise

    for result in results:
        number = result.get("number")
        status = result.get("status")
        action = result.get("action")
        print(f"→ Card {number}: {action} ({status})")

def chunk_cards(cards, chunk_size=200):
    for i in range(0, len(cards), chunk_size):
        yield cards[i:i + chunk_size]

def main():
    all_cards = get_loyalty_cards()
    print(f"\nTotal cards fetched: {len(all_cards)}\n")

    for batch in chunk_cards(all_cards):
        delete_loyalty_cards_batch(batch)

if __name__ == "__main__":
    main()
