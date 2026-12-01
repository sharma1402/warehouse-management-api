from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()

ROLES = {
    "admin": "demo_admin",
    "auditor": "demo_auditor",
    "technician": "demo_technician",
}

# Adjust this only if your dashboard URL differs.
ENDPOINTS = {
    "locations": "/api/locations/",
    "dashboard": "/api/dashboard/",
    "load": "/api/operations/load/",
    "unload": "/api/operations/unload/",
}

results = []

def check(role, endpoint, method, expected):
    username = ROLES[role]
    user = User.objects.get(username=username, is_active=True)

    client = APIClient()
    client.defaults["HTTP_HOST"] = "localhost"
    client.force_authenticate(user=user)

    response = getattr(client, method)(endpoint, {}, format="json")
    actual = response.status_code

    passed = (
        actual in expected
        if isinstance(expected, tuple)
        else actual == expected
    )

    results.append(passed)

    status = "PASS" if passed else "FAIL"
    print(
        f"{status}: {role.upper():12} "
        f"{method.upper():6} {endpoint:28} "
        f"HTTP {actual} (expected {expected})"
    )


print("\n--- BACKEND ROLE PERMISSION VERIFICATION ---\n")

# Everyone can inspect warehouse locations.
for role in ROLES:
    check(role, ENDPOINTS["locations"], "get", 200)

# Admin and auditor can access the dashboard.
check("admin", ENDPOINTS["dashboard"], "get", 200)
check("auditor", ENDPOINTS["dashboard"], "get", 200)
check("technician", ENDPOINTS["dashboard"], "get", 403)

# Admin and technician can perform stock operations.
# Invalid empty payloads are intentional: no stock is changed.
for role in ("admin", "technician"):
    check(role, ENDPOINTS["load"], "post", (400, 404))
    check(role, ENDPOINTS["unload"], "post", (400, 404))

# Auditor must be denied stock operations.
check("auditor", ENDPOINTS["load"], "post", 403)
check("auditor", ENDPOINTS["unload"], "post", 403)

print("\n---------------------------------------------")
print(f"RESULT: {sum(results)}/{len(results)} checks passed")

if not all(results):
    raise SystemExit("Backend permission verification FAILED.")

print("All backend permission checks passed.")
