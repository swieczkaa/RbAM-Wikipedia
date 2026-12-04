import requests

OUTPUT_FILE = "bot_usernames.txt"


def get_bots(api_url, user_agent):
    headers = {"User-Agent": user_agent}

    bots = set()
    aucontinue = None

    while True:
        params = {
            "action": "query",
            "list": "allusers",
            "augroup": "bot",
            "aulimit": "max",
            "format": "json"
        }

        if aucontinue:
            params["aucontinue"] = aucontinue

        r = requests.get(api_url, params=params, headers=headers)

        if r.status_code != 200:
            print("HTTP ERROR:", r.status_code)
            print(r.text[:200])
            break

        try:
            data = r.json()
        except Exception:
            print("NON-JSON RESPONSE:")
            print(r.text[:500])
            break

        if "query" not in data:
            print("Unexpected response:", data)
            break

        for user in data["query"]["allusers"]:
            bots.add(user["name"])

        if "continue" in data:
            aucontinue = data["continue"]["aucontinue"]
        else:
            break

    return bots


# Wikipedia bots
wiki_bots = get_bots(
    "https://en.wikipedia.org/w/api.php",
    "ArgMining/1.0 (maja.swieczkowska@kcl.ac.uk)"
)

# Wikidata bots - initial study included Wikidata, not necessary anymore
wikidata_bots = get_bots(
    "https://www.wikidata.org/w/api.php",
    "ArgMining/1.0 (maja.swieczkowska@kcl.ac.uk)"
)

all_bots = wiki_bots.union(wikidata_bots)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    for bot in sorted(all_bots):
        f.write(bot + "\n")

print(f"Saved {len(all_bots)} bot usernames.")