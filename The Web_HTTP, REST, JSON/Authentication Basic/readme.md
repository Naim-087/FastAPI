# Authentication Basics

## 1. What is Authentication?

**Authentication** is the process of verifying the identity of a user, application, or service before allowing access to a protected API.

Authentication answers:

> Who are you?

Authorization answers:

> What are you allowed to do?

### Authentication vs Authorization

| Authentication | Authorization |
|---|---|
| Verifies identity | Checks permissions |
| Happens before authorization | Determines resource access |
| Example: Login with credentials | Example: Access admin dashboard |

## 2. API Keys

An **API Key** is a unique string used to identify and authenticate an application when accessing an API.

Example:

```text
sk_test_123456789abcdef
```

API keys are commonly used for:

- Identifying applications.
- Controlling API access.
- Tracking API usage.
- Applying rate limits.

### Sending an API Key

API keys are commonly sent through HTTP headers.

```python
import requests

url = "https://api.example.com/users"

headers = {
    "X-API-Key": "YOUR_API_KEY"
}

response = requests.get(url, headers=headers)

print(response.status_code)
print(response.json())
```

## 3. Bearer Tokens

A **Bearer Token** is an authentication credential that grants access to protected API resources.

Whoever possesses a valid bearer token can use it to access the resources permitted by that token.

Bearer tokens are commonly used in modern REST APIs.

Example:

```text
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### Sending a Bearer Token

```python
import requests

url = "https://api.example.com/profile"

token = "YOUR_ACCESS_TOKEN"

headers = {
    "Authorization": f"Bearer {token}"
}

response = requests.get(url, headers=headers)

print(response.json())
```

HTTP request format:

```http
GET /api/profile HTTP/1.1
Host: example.com
Authorization: Bearer YOUR_ACCESS_TOKEN
```

**Note:** Bearer tokens can be JWTs or opaque strings. They do not have to be JWTs.

## 4. Authorization Headers

HTTP headers carry additional information with requests and responses.

The `Authorization` header is used to send authentication credentials to an API.

### Common Authentication Header Formats

**1. Bearer Authentication**

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

**2. Basic Authentication**

```http
Authorization: Basic BASE64_ENCODED_CREDENTIALS
```

Basic authentication encodes a username and password using Base64.

**Important:** Base64 is encoding, not encryption. Always use HTTPS.

**3. API Key Authentication**

```http
X-API-Key: YOUR_API_KEY
```

## 5. API Key vs Bearer Token

| Feature | API Key | Bearer Token |
|---|---|---|
| Purpose | Identify an application | Grant access to resources |
| Common usage | Application authentication | User/API authentication |
| Expiration | Often long-lived | Often short-lived |
| Format | Custom string | JWT or opaque string |
| Permissions | Configured per key | Can include scopes and permissions |

These are common patterns, not strict technical limitations.

## 6. Why Secrets Should Not Be Embedded in URLs

Never put sensitive API keys or access tokens directly inside URLs.

### Bad Practice

```python
url = "https://api.example.com/users?api_key=SECRET_KEY"
```

Why is this dangerous?

- URLs may be stored in browser history.
- URLs may appear in server logs.
- URLs may be recorded by monitoring tools.
- URLs may leak through referrer information.
- URLs can accidentally be shared.

### Good Practice

Send authentication credentials through HTTP headers.

```python
headers = {
    "Authorization": "Bearer YOUR_ACCESS_TOKEN"
}

response = requests.get(
    "https://api.example.com/users",
    headers=headers
)
```

## 7. Why Secrets Should Not Be Embedded in Client Code

Never hardcode private API keys or secrets in frontend applications.

### Bad Practice

```javascript
// BAD PRACTICE
const API_KEY = "sk_secret_123456";

fetch("https://api.example.com/data", {
    headers: {
        "X-API-Key": API_KEY
    }
});
```

Anyone can inspect frontend JavaScript through browser developer tools and potentially extract the API key.

### Recommended Architecture

```text
Frontend Application
       |
       | HTTP Request
       v
Backend Application
       |
       | Secure API Key
       v
External API
```

The backend securely stores credentials and communicates with external services.

## 8. Environment Variables for Secret Management

Environment variables help keep sensitive credentials separate from application source code.

### Step 1: Install Dependencies

```bash
pip install python-dotenv requests
```

### Step 2: Create a `.env` File

```env
API_KEY=your_secret_api_key
```

### Step 3: Load Environment Variables

```python
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

url = "https://api.example.com/users"

headers = {
    "X-API-Key": API_KEY
}

response = requests.get(url, headers=headers)

print(response.json())
```

### Step 4: Add `.env` to `.gitignore`

```gitignore
.env
__pycache__/
```

This prevents accidentally committing your environment file to Git.

**Security Best Practices:**

- Never upload `.env` files to GitHub.
- Use HTTPS for API communication.
- Rotate compromised API keys.
- Apply minimum required permissions.
- Avoid printing tokens in application logs.
- Use token expiration and revocation where supported.

## 9. HTTP Authentication Status Codes

| Status Code | Meaning | Explanation |
|---|---|---|
| `200` | OK | Request successful |
| `401` | Unauthorized | Missing or invalid authentication |
| `403` | Forbidden | Insufficient permissions |
| `404` | Not Found | Requested resource does not exist |
| `429` | Too Many Requests | Rate limit exceeded |

**Remember:**

- `401` → Authentication problem.
- `403` → Authorization/permission problem.

## 10. Practical Exercise: API Key Authentication with FastAPI

Build a protected API endpoint that requires a valid API key.

### Project Structure

```text
authentication_project/
│
├── main.py
├── .env
└── .gitignore
```

### Install Dependencies

```bash
pip install fastapi uvicorn python-dotenv
```

### main.py

```python
import os

from fastapi import FastAPI, Header, HTTPException
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

API_KEY = os.getenv("API_KEY")


@app.get("/protected")
def protected_route(
    x_api_key: str | None = Header(default=None)
):

    if not API_KEY or x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key"
        )

    return {
        "message": "Authentication successful!",
        "data": "Welcome to the protected API."
    }
```

### .env

```env
API_KEY=my_secret_key_123
```

### Run the Application

```bash
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

Test the endpoint with:

1. No API key.
2. An incorrect API key.
3. The correct API key.

Observe the different HTTP responses.

**Note:** This is a learning example. Production authentication requires additional security measures, including secure secret comparison, key rotation, HTTPS, and an appropriate authentication strategy.

## 11. Key Takeaways

| Concept | Description |
|---|---|
| Authentication | Verifies identity |
| Authorization | Determines permissions |
| API Key | Identifies/authenticates an application |
| Bearer Token | Grants access to protected resources |
| Authorization Header | Carries authentication credentials |
| Environment Variables | Store configuration and secrets |
| HTTPS | Protects data during transmission |
| `.gitignore` | Prevents committing sensitive files |

## 12. Next Learning Topics

After understanding authentication basics, study:

1. **JWT Authentication** — Understanding JSON Web Tokens.
2. **Access & Refresh Tokens** — Managing user sessions.
3. **Password Hashing** — Securely storing passwords.
4. **OAuth 2.0** — Delegated authorization.
5. **Role-Based Access Control (RBAC)** — Managing user permissions.
6. **FastAPI Security** — Implementing authentication in REST APIs.

---

**Goal:** Understand how APIs authenticate clients, protect sensitive credentials, and control access to protected resources.

**Relevance to AI Engineering:** Authentication is essential when integrating OpenAI APIs, Hugging Face services, cloud AI platforms, and third-party machine learning APIs.