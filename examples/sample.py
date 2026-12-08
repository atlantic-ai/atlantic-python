from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.organizations.list_organizations()
