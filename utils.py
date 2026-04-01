def check_role(user_role, action):
    permissions = {
        "admin": ["create", "read", "update", "delete"],
        "analyst": ["read"],
        "viewer": ["read"]
    }
    return action in permissions.get(user_role, [])
