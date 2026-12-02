# HTTP Methods & Idempotency

## 1. Introduction

HTTP methods define the action a client wants a server to perform on a resource.

In REST APIs, the most commonly used methods are:

- **GET** – Retrieve resources.
- **POST** – Create a resource or submit data.
- **PUT** – Completely replace a resource.
- **PATCH** – Partially update a resource.
- **DELETE** – Remove a resource.

## 2. Common HTTP Methods

| Method | Purpose | Example |
|---|---|---|
| GET | Retrieve data | `GET /students/1` |
| POST | Create a new resource | `POST /students` |
| PUT | Replace an existing resource | `PUT /students/1` |
| PATCH | Partially update a resource | `PATCH /students/1` |
| DELETE | Delete a resource | `DELETE /students/1` |

### Practical Example

Suppose we have a Student Management API.

**GET – Retrieve a student**

```http
GET /students/1
```

**POST – Create a student**

```http
POST /students
Content-Type: application/json

{
    "name": "Rahim",
    "age": 22,
    "marks": 85
}
```

**PUT – Replace a student's information**

```http
PUT /students/1
Content-Type: application/json

{
    "name": "Karim",
    "age": 23,
    "marks": 90
}
```

**PATCH – Update only specific information**

```http
PATCH /students/1
Content-Type: application/json

{
    "marks": 95
}
```

**DELETE – Remove a student**

```http
DELETE /students/1
```

## 3. What Is Idempotency?

Idempotency is an HTTP concept that describes whether making the same request multiple times produces the same intended effect on the server as making it once.

In simple terms:

**If you send the same request multiple times, does the server's resulting state remain the same?**

### Example

Suppose a student has 80 marks.

You send:

```http
PUT /students/1
```

With this body:

```json
{
    "marks": 90
}
```

Sending this request once changes the marks to 90.

Sending it five times still leaves the marks at 90.

Therefore, this PUT operation is idempotent.

## 4. Idempotency of HTTP Methods

| HTTP Method | Idempotent? | Explanation |
|---|---|---|
| GET | Yes | Repeated requests retrieve the resource without changing its state. |
| POST | Generally No | Repeated requests may create multiple resources. |
| PUT | Yes | Repeatedly setting a resource to the same representation has the same intended effect. |
| PATCH | Depends | Some partial updates are idempotent; others are not. |
| DELETE | Yes | Deleting the same resource repeatedly has the same intended final state. |

**Important:** Idempotency concerns the intended effect on server state, not whether every response is identical.

For example, the first DELETE request might return `204 No Content`, while a repeated DELETE might return `404 Not Found`. The resource is still deleted in both cases.

## 5. Safe vs Idempotent Methods

These concepts are related but different.

- **Safe:** The method is intended not to modify server state.
- **Idempotent:** Repeating the same request has the same intended effect on server state.

| Method | Safe | Idempotent |
|---|---|---|
| GET | Yes | Yes |
| POST | No | Generally No |
| PUT | No | Yes |
| PATCH | No | Depends |
| DELETE | No | Yes |

## 6. Why Is Idempotency Important?

Idempotency is particularly useful in backend systems because:

1. **Network failures:** A client may retry a request when it does not receive a response.
2. **Payment systems:** Prevents accidental duplicate transactions when implemented with idempotency keys.
3. **API reliability:** Makes repeated requests safer.
4. **Distributed systems:** Helps handle retries and uncertain request outcomes.

For example, a payment API may accept an `Idempotency-Key` header to ensure that retrying the same payment request does not charge the customer multiple times.

## 7. Key Takeaways

- HTTP methods define the operation performed on a resource.
- GET retrieves data.
- POST generally creates resources.
- PUT replaces a resource.
- PATCH partially updates a resource.
- DELETE removes a resource.
- Idempotency means repeated identical requests have the same intended effect on server state.
- GET, PUT, and DELETE are idempotent by HTTP semantics.
- POST is generally non-idempotent.
- PATCH idempotency depends on the operation.

## 8. Practice Tasks

1. Create five example API requests using GET, POST, PUT, PATCH, and DELETE.
2. Explain the difference between PUT and PATCH.
3. Test whether repeating a POST request creates duplicate resources.
4. Send the same PUT request multiple times and observe the result.
5. Explain why DELETE is idempotent even if repeated requests return different status codes.

**Learning Outcome:** Understand HTTP methods, distinguish PUT from PATCH, and identify how idempotency affects API design and request retries.

**Next Topic:** HTTP Status Codes.