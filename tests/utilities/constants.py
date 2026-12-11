import os

# Timeout configuration
MEDIUM_TIMEOUT = 15
LONG_TIMEOUT = 30

# Account information
USER_EMAIL = "hienphan.automation@gmail.com"
PASSWORD = os.environ.get("TEST_ACCOUNT_PASSWORD", "")
