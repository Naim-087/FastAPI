# HTTP Request/Response Cycle

## 1. Introduction

HTTP (Hypertext Transfer Protocol) is an application-layer protocol used for communication between clients and servers.

It defines how a client sends a request to a server and how the server returns a response.

**Example:**

When you open a website in your browser:
1. Your browser sends an HTTP request.
2. The server receives and processes the request.
3. The server sends an HTTP response.
4. Your browser displays the returned content.

## 2. How the HTTP Request/Response Cycle Works

The complete communication process:

```text
       CLIENT (Browser / Application)
                    |
                    |
             1. HTTP Request
          (URL, Method, Headers,
                  Body)
                    |
                    v
              HTTP SERVER
                    |
             2. Process Request
          - Validate request
          - Check authentication
          - Execute application logic
          - Access database if needed
                    |
                    v
             3. HTTP Response
          (Status Code, Headers,
                  Body)
                    |
                    v
       CLIENT (Browser / Application)
                    |
             4. Process Response
          - Check status code
          - Read response headers
          - Process response body
          - Display or use data
```

## 3. Components of an HTTP Request

An HTTP request contains several important components.

### A. URL (Uniform Resource Locator)

A URL identifies the resource that the client wants to access.

Example:

```text
https://api.example.com/students/101?details=true
```

URL components:

| Component | Example | Description |
|---|---|---|
| Scheme | `https` | Communication protocol |
| Host | `api.example.com` | Server address |
| Path | `/students/101` | Requested resource |
| Query parameter | `details=true` | Additional request information |

### B. HTTP Methods

HTTP methods define what action the client wants the server to perform.

| Method | Purpose |
|---|---|
| GET | Retrieve data |
| POST | Create a resource or submit data |
| PUT | Replace a resource |
| PATCH | Partially update a resource |
| DELETE | Delete a resource |

Example:

```http
GET /students/101 HTTP/1.1
```

This requests student information with ID 101.

### C. HTTP Headers

Headers provide additional information about the request.

Example:

```http
Content-Type: application/json
Accept: application/json
Authorization: Bearer your_access_token
```

Common request headers:

| Header | Purpose |
|---|---|
| Content-Type | Specifies the request body format |
| Accept | Specifies the response formats the client accepts |
| Authorization | Provides authentication credentials |
| User-Agent | Identifies the client application |

### D. HTTP Request Body

The request body contains data sent by the client to the server.

It is commonly used with POST, PUT, and PATCH requests.

Example JSON request body:

```json
{
    "name": "Rahim",
    "age": 22,
    "marks": 85
}
```

The server can use this information to create or update a student record.

## 4. How the Server Processes a Request

After receiving the request, the server performs several operations.

1. **Receive request:** The server receives the HTTP request.
2. **Route matching:** It identifies the endpoint that should handle the request.
3. **Validation:** It checks whether the provided data is valid.
4. **Authentication and authorization:** It verifies the user's identity and permissions when required.
5. **Business logic:** It executes the required application logic.
6. **Database operation:** It retrieves, creates, updates, or deletes data when necessary.
7. **Generate response:** It prepares an HTTP response.

Example:

A client sends a request to:

```http
GET /students/101
```

The server searches for student ID 101 and prepares the corresponding response.

## 5. Components of an HTTP Response

After processing the request, the server sends an HTTP response.

An HTTP response contains three main components.

### A. Status Code

A status code indicates the result of the request.

| Status Code | Meaning |
|---|---|
| 200 OK | Request successful |
| 201 Created | Resource successfully created |
| 204 No Content | Successful request without response body |
| 400 Bad Request | Invalid request |
| 401 Unauthorized | Authentication required or invalid |
| 403 Forbidden | Access not permitted |
| 404 Not Found | Resource not found |
| 500 Internal Server Error | Server encountered an error |

Status code categories:

- 1xx – Informational
- 2xx – Success
- 3xx – Redirection
- 4xx – Client errors
- 5xx – Server errors

### B. Response Headers

Response headers provide information about the returned response.

Example:

```http
Content-Type: application/json
Cache-Control: no-cache
```

Common response headers:

| Header | Purpose |
|---|---|
| Content-Type | Specifies response body format |
| Content-Length | Indicates response body size in bytes |
| Cache-Control | Defines caching behavior |
| Set-Cookie | Sends cookies to the client |

### C. Response Body

The response body contains the data returned by the server.

Example:

```json
{
    "id": 101,
    "name": "Rahim",
    "age": 22,
    "marks": 85
}
```

The client receives this JSON data and can display or process it.

## 6. Complete HTTP Request/Response Example

Suppose a client wants to retrieve student information.

### Client Request

```http
GET /students/101 HTTP/1.1
Host: api.example.com
Accept: application/json
```

### Server Response

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
    "id": 101,
    "name": "Rahim",
    "age": 22,
    "marks": 85
}
```

Explanation:

- `GET` specifies the requested action.
- `/students/101` identifies the resource.
- `200 OK` indicates success.
- `Content-Type` indicates that the response contains JSON.
- The response body contains the student information.

## 7. Practical Example Using Python

Python provides the `requests` library for making HTTP requests.

Install it:

```bash
pip install requests
```

Example:

```python
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

print("Status Code:", response.status_code)
print("Response Headers:", response.headers)
print("Response Body:", response.json())
```

This example:

1. Sends a GET request to an external API.
2. Receives the server response.
3. Displays the status code.
4. Displays response headers.
5. Converts the JSON response into a Python dictionary.

## 8. Inspecting HTTP Requests with curl

`curl` is a command-line tool used to send HTTP requests and inspect responses.

Example GET request:

```bash
curl -i https://jsonplaceholder.typicode.com/posts/1
```

The `-i` option includes response headers in the output.

Example POST request:

```bash
curl -X POST https://jsonplaceholder.typicode.com/posts \
-H "Content-Type: application/json" \
-d "{\"title\":\"Python Backend\",\"body\":\"Learning HTTP\",\"userId\":1}"
```

This sends JSON data to the API.

## 9. HTTP vs HTTPS

| HTTP | HTTPS |
|---|---|
| Communication is not encrypted | Communication is encrypted using TLS |
| Data can be exposed during transmission | Protects data during transmission |
| Uses port 80 by default | Uses port 443 by default |
| No TLS protection | Provides TLS protection |

HTTPS is recommended for applications that transmit sensitive information, credentials, or authentication tokens.

## 10. Important Concepts to Remember

- HTTP follows a client-server request/response model.
- A URL identifies the requested resource.
- HTTP methods define the intended action.
- Headers provide additional request and response information.
- The request body carries data to the server.
- The server processes the request and generates a response.
- Status codes communicate the result of a request.
- The response body contains the returned information.
- HTTPS protects communication using TLS.

## 11. Practice Tasks

1. Send a GET request using Python's `requests` library.
2. Print the response status code, headers, and JSON body.
3. Send a POST request with a JSON body.
4. Experiment with different URLs and observe 404 responses.
5. Use curl to inspect an API response.
6. Identify the URL, method, headers, body, and status code in a request/response example.

## 12. Learning Outcome

After completing this topic, you should be able to:

- Explain the complete HTTP request/response cycle.
- Identify the components of HTTP requests and responses.
- Understand common HTTP methods and status codes.
- Send HTTP requests using Python and curl.
- Inspect and interpret API responses.
- Understand how clients and servers communicate in backend applications.

**Next Topic:** HTTP Methods & Idempotency.