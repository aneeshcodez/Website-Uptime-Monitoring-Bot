
from app.storage import (
    setup_db,
    add_site,
    get_site,
    update_site,
    save_status
)

test_url = "https://storage-migration-test.example"
test_email = "test@example.com"

# 1. Check database connection
setup_db()

# 2. Add a website if it doesn't already exist
result = get_site(test_url, test_email)

if result is None:
    add_site(test_url, test_email)
    print("1. Website added successfully.")
else:
    print("1. Website already exists.")

# 3. Retrieve website state
result = get_site(test_url, test_email)
print("2. Retrieved state:", result)

# 4. Update website state
update_site(test_url, "DOWN", 1)
print("3. Website state updated.")

# 5. Save status history
save_status(test_url, "DOWN")
print("4. Status history saved.")

# Verify updated state
result = get_site(test_url, test_email)
print("5. Final state:", result)
