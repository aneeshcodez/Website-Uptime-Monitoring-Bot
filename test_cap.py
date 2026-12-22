
from app.storage import add_site, get_site

test_email = "cap-test@example.com"

test_urls = [
    "https://cap-test-1.example",
    "https://cap-test-2.example",
    "https://cap-test-3.example",
    "https://cap-test-4.example"
]

for url in test_urls:
    result = add_site(url, test_email)
    print(url, ":", result)

print("\nFinal verification:")

for url in test_urls:
    print(url, ":", get_site(url, test_email))
