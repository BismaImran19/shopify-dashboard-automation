import requests

# Try with your store URL but different approach
STORE_URL    = "bisma-test-store.myshopify.com"
ACCESS_TOKEN = "your_token_here"  # set your real token as an environment variable, never commit it directly
headers = {
    "X-Shopify-Access-Token": ACCESS_TOKEN,
    "Content-Type": "application/json"
}

# Try products first — simpler permission
url = f"https://{STORE_URL}/admin/api/2024-04/products.json?limit=5"

print("Testing with products endpoint...")
response = requests.get(url, headers=headers, timeout=30)
print(f"Status: {response.status_code}")
print(f"Response: {response.text[:300]}")