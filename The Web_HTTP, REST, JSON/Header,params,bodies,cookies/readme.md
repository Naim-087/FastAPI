# Headers, Parameters, Bodies & Cookies

## Overview

HTTP requests contain different components that allow clients and servers to exchange information. Understanding these components is essential for building REST APIs, handling user input, managing authentication, and transferring data.

## 1. HTTP Headers

Headers provide additional metadata about an HTTP request or response.

**Common HTTP headers:**

| Header | Purpose |
|---|---|
| `Content-Type` | Defines the format of the request body |
| `Accept` | Specifies the expected response format |
| `Authorization` | Provides authentication credentials |
| `User-Agent` | Identifies the client making the request |
| `Cookie` | Sends stored cookies to the server |
| `Cache-Control` | Controls caching behavior |

**Example:**

```http
GET /api/users HTTP/1.1
Host: example.com
Accept: application/json
Authorization: Bearer your_token
```

## 2. Query Parameters

Query parameters pass additional information through the URL. They are commonly used for searching, filtering, sorting, and pagination.

- Start with `?`.
- Multiple parameters are separated using `&`.
- They are generally optional.

**Example:**

```http
GET /api/users?name=naim&age=25
```

Here, `name` and `age` are query parameters.

## 3. Path Parameters

Path parameters identify a specific resource within an API endpoint.

**Example:**

```http
GET /api/users/101
```

Here, `101` identifies the user whose information is requested.

**FastAPI example:**

```python
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}
```

## 4. Request Bodies

A request body contains data sent from a client to a server. It is commonly used with `POST`, `PUT`, and `PATCH` methods.

**Example:**

```http
POST /api/users
Content-Type: application/json

{
    "name": "Naim",
    "email": "naim@example.com"
}
```

In FastAPI, Pydantic models validate incoming request data.

## 5. Content Types

Content-Type specifies the media format of the request body.

| Content-Type | Description |
|---|---|
| `application/json` | JSON data |
| `application/x-www-form-urlencoded` | URL-encoded form data |
| `multipart/form-data` | File uploads and form fields |
| `text/plain` | Plain text |
| `application/xml` | XML data |

**Example:**

```http
POST /api/users
Content-Type: application/json
```

The server uses this information to interpret the incoming request body correctly.

## 6. Cookies

Cookies are small pieces of data stored by a browser and automatically sent with subsequent matching requests.

**Common use cases:**
- Session management
- Authentication
- User preferences
- Maintaining user state

**Example:**

Server response:

```http
Set-Cookie: session_id=abc123; HttpOnly; Secure
```

Subsequent browser request:

```http
Cookie: session_id=abc123
```

**Important cookie security attributes:**

| Attribute | Purpose |
|---|---|
| `HttpOnly` | Prevents JavaScript access to the cookie |
| `Secure` | Sends cookies only over HTTPS |
| `SameSite` | Controls cross-site cookie sending |

Never store plain-text passwords in cookies.

## 7. Practical Comparison

| Component | Main Purpose | Example |
|---|---|---|
| Headers | Request/response metadata | `Authorization: Bearer token` |
| Query Parameters | Optional filtering or searching | `?page=2` |
| Path Parameters | Identify a resource | `/users/101` |
| Request Body | Send data to the server | `{"name": "Naim"}` |
| Content-Type | Specify data format | `application/json` |
| Cookies | Maintain client-side state | `session_id=abc123` |

## 8. Practical Exercises

- Send HTTP requests with custom headers using Python `requests`.
- Implement query parameters in FastAPI.
- Create API endpoints using path parameters.
- Accept and validate JSON request bodies with Pydantic.
- Experiment with different Content-Type values.
- Set and retrieve cookies using FastAPI.
- Inspect request headers, parameters, bodies, and cookies using Postman.

## Learning Objectives

By completing this module, you should be able to:

- Understand the structure of HTTP requests and responses.
- Differentiate between query and path parameters.
- Send and validate request body data.
- Understand HTTP headers and content types.
- Manage cookies and understand their security attributes.
- Implement these concepts when building REST APIs with Python and FastAPI.