import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from service.auth_service import AuthService

try:
    result = AuthService.login("admin", "admin123")

    if result:
        print("Authentication successful!")
    else:
        print("Invalid username or password")

except Exception as e:
    print("Error:", e)