import json
import os
import urllib.request


def main() -> int:
    token = os.getenv("MONDAY_API_TOKEN")
    item_id = os.getenv("MONDAY_ITEM_ID", "2930405081")
    run_status = os.getenv("WORKFLOW_STATUS", "unknown")
    run_url = os.getenv("WORKFLOW_RUN_URL", "")
    if not token:
        print("Monday.com sync skipped: MONDAY_API_TOKEN is not configured.")
        return 0

    body = (
        "<p>Automated GitHub health-check status: <strong>" + run_status +
        "</strong>.</p><p>No video media was processed or published by this scaffold.</p>" +
        (f'<p><a href="{run_url}">View GitHub run</a></p>' if run_url else "")
    )
    query = "mutation ($item: ID!, $body: String!) { create_update(item_id: $item, body: $body) { id } }"
    payload = json.dumps({"query": query, "variables": {"item": str(item_id), "body": body}}).encode()
    request = urllib.request.Request(
        "https://api.monday.com/v2",
        data=payload,
        headers={"Authorization": token, "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.loads(response.read().decode())
    if result.get("errors"):
        raise RuntimeError("Monday.com API returned an error; check token permissions.")
    print("Monday.com progress update created.")
    return 0


if __name__ == "__main__":
    main()
