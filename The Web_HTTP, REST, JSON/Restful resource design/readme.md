# RESTful Resource Design

## 1. What is RESTful Resource Design?

RESTful Resource Design is the practice of organizing an API around **resources** and providing consistent URLs and HTTP methods to interact with them.

A resource represents an entity or object in an application.

Examples:
- Students
- Users
- Products
- Orders
- Courses
- Books

In REST, resources are identified using URLs, and HTTP methods define what operation should be performed on them.

**Example:**

```http
GET /students
```

This endpoint retrieves a collection of students.

```http
GET /students/101
```

This endpoint retrieves a specific student.

---

## 2. Resource Naming Conventions

Follow these conventions when designing RESTful endpoints.

### Use Nouns, Not Verbs

Resources should be represented by nouns.

**Bad design:**

```http
GET /getStudents
POST /createStudent
GET /deleteStudent/101
```

**Good design:**

```http
GET    /students
POST   /students
GET    /students/101
DELETE /students/101
```

### Use Plural Nouns

Use plural resource names for consistency.

```http
/students
/products
/users
/orders
```

### Use Hierarchical Relationships

Use nested resources when one resource belongs to another.

```http
GET /students/101/courses
```

Retrieves all courses associated with student 101.

```http
GET /students/101/courses/5
```

Retrieves course 5 associated with student 101.

Avoid deeply nested URLs. Usually, two or three resource levels are sufficient.

---

## 3. HTTP Methods and Resource Operations

HTTP methods define how clients interact with resources.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/students` | Retrieve all students |
| GET | `/students/101` | Retrieve one student |
| POST | `/students` | Create a student |
| PUT | `/students/101` | Replace a student |
| PATCH | `/students/101` | Partially update a student |
| DELETE | `/students/101` | Delete a student |

### Example: Creating a Student

**Request:**

```http
POST /students
Content-Type: application/json
```

**Request Body:**

```json
{
    "name": "Naim",
    "email": "naim@example.com",
    "age": 23
}
```

**Response:**

```http
201 Created
```

```json
{
    "id": 101,
    "name": "Naim",
    "email": "naim@example.com",
    "age": 23
}
```

---

## 4. Path Parameters vs Query Parameters

### Path Parameters

Use path parameters to identify a specific resource.

```http
GET /students/101
```

Here, `101` identifies a particular student.

### Query Parameters

Use query parameters for filtering, sorting, searching, and pagination.

**Filtering:**

```http
GET /students?age=23
```

**Searching:**

```http
GET /students?search=naim
```

**Pagination:**

```http
GET /students?page=1&limit=10
```

**Sorting:**

```http
GET /students?sort_by=name&order=asc
```

---

## 5. Filtering, Sorting, and Pagination

For larger collections, clients should be able to retrieve only the data they need.

Example:

```http
GET /products?category=electronics&sort_by=price&order=asc&page=1&limit=20
```

This endpoint:

- Filters products by category.
- Sorts products by price.
- Retrieves the first page.
- Returns up to 20 products.

These operations improve API usability and efficiency.

---

## 6. HTTP Status Codes

Use appropriate HTTP status codes to communicate the result of an operation.

| Status Code | Meaning | Use Case |
|---|---|---|
| 200 OK | Request successful | Retrieve or update resource |
| 201 Created | Resource created | Successful POST |
| 204 No Content | Successful, no response body | Successful DELETE |
| 400 Bad Request | Invalid request | Incorrect request parameters |
| 401 Unauthorized | Authentication required | Missing or invalid authentication |
| 403 Forbidden | Access denied | Insufficient permissions |
| 404 Not Found | Resource not found | Student does not exist |
| 409 Conflict | Resource conflict | Duplicate email |
| 422 Unprocessable Content | Validation failed | Invalid input data |
| 500 Internal Server Error | Server error | Unexpected server failure |

---

## 7. Complete RESTful API Design Example

Consider a simple Student Management System.

### Resource: Students

| Operation | HTTP Method | Endpoint |
|---|---|---|
| Get all students | GET | `/students` |
| Get one student | GET | `/students/{student_id}` |
| Create student | POST | `/students` |
| Update student | PUT | `/students/{student_id}` |
| Partially update student | PATCH | `/students/{student_id}` |
| Delete student | DELETE | `/students/{student_id}` |

### Resource: Courses

| Operation | HTTP Method | Endpoint |
|---|---|---|
| Get all courses | GET | `/courses` |
| Get one course | GET | `/courses/{course_id}` |
| Create course | POST | `/courses` |
| Update course | PUT | `/courses/{course_id}` |
| Delete course | DELETE | `/courses/{course_id}` |

### Student-Course Relationships

```http
GET    /students/101/courses
POST   /students/101/courses
DELETE /students/101/courses/5
```

These endpoints manage the courses associated with a student.

---

## 8. API Versioning

API versioning allows you to introduce changes without breaking existing clients.

A common approach is URL-based versioning.

```http
/api/v1/students
/api/v2/students
```

For example:

- `v1` represents the first version of the API.
- `v2` can introduce new response structures or functionality.

Versioning is particularly useful for production applications.

---

## 9. Best Practices

Follow these principles when designing RESTful APIs:

1. Use nouns instead of verbs in endpoint names.
2. Use plural resource names consistently.
3. Use HTTP methods according to their intended operations.
4. Use path parameters to identify resources.
5. Use query parameters for filtering, sorting, and pagination.
6. Return appropriate HTTP status codes.
7. Use JSON as the standard request and response format when appropriate.
8. Keep endpoint naming consistent.
9. Avoid unnecessarily deep resource nesting.
10. Use API versioning when maintaining evolving APIs.

---

## 10. Key Takeaways

RESTful resource design is about creating predictable, consistent, and understandable API endpoints.

Remember:

- **URL:** Identifies a resource.
- **HTTP Method:** Defines the operation.
- **Request Body:** Contains data sent to the server.
- **Query Parameters:** Control filtering, sorting, and pagination.
- **Status Code:** Communicates the result.

A well-designed REST API should be easy to understand, maintain, extend, and consume.