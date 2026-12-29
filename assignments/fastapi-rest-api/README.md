# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API in Python with FastAPI to manage tasks. Practice defining HTTP routes, accepting and validating JSON data, and returning appropriate responses and status codes.

## 📝 Tasks

### 🛠️ Create the API and Read Task Data

#### Description
Create a FastAPI application for managing tasks, using an in-memory collection so you can focus on the API rather than database setup. Add routes that let a client retrieve all tasks or one task by its ID.

#### Requirements
Completed program should:

- Create a FastAPI application that can be run with an ASGI server such as Uvicorn.
- Store task records in memory, with each task having a unique ID, a title, and a completed status.
- Provide `GET /tasks` to return all tasks as JSON.
- Provide `GET /tasks/{task_id}` to return one task, or a `404 Not Found` response when the ID does not exist.
- Make the interactive API documentation available at `/docs`.


### 🛠️ Add Create, Update, and Delete Routes

#### Description
Expand the API so clients can create a task, change an existing task, and delete a task. Use Pydantic models to describe and validate the JSON request data.

#### Requirements
Completed program should:

- Define request models for creating and updating tasks, including a non-empty title and a completed status.
- Provide `POST /tasks` to add a task with a unique ID and return the created task with a `201 Created` status.
- Provide `PUT /tasks/{task_id}` to update an existing task, or return `404 Not Found` if it does not exist.
- Provide `DELETE /tasks/{task_id}` to remove an existing task and return `404 Not Found` if it does not exist.
- Return a `204 No Content` status after a successful delete.
- Verify each route and its success or error response using `/docs` or another HTTP client.
