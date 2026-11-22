# Assignment 5 – Student Course Manager REST API

## Description

For Assignment 5, I continued working on my Student Course Manager from the previous assignment using C# and ASP.NET Core.

The application allows users to view, add, update, and delete courses. I also added a search feature that uses LINQ to find courses by instructor name.

The frontend uses HTML, CSS, and JavaScript to communicate with the C# API.

## Features

- View all available courses.
- Search for a course by its ID.
- Add new courses.
- Update existing courses.
- Delete courses.
- Search courses by instructor using LINQ.
- Display total courses, total credits, and average credits.
- Validate course information and return HTTP error codes.

## API Endpoints

| Method | Endpoint                        | Description                  |
| ------ | ------------------------------- | ---------------------------- |
| GET    | `/api/courses`                  | Get all courses              |
| GET    | `/api/courses/3`                | Get a course by ID           |
| POST   | `/api/courses`                  | Add a new course             |
| PUT    | `/api/courses/6`                | Update a course              |
| DELETE | `/api/courses/6`                | Delete a course              |
| GET    | `/api/courses/instructor/Jones` | Search courses by instructor |

## Validation

The API checks that all required course information is provided and that credits are between 1 and 6.

- **200 OK:** Request successful.
- **201 Created:** Course added successfully.
- **204 No Content:** Course deleted successfully.
- **400 Bad Request:** Invalid course information.
- **404 Not Found:** Course does not exist or no instructor matches.

## How to Run

1. Open the `Assignment5` folder in Visual Studio Code.

2. Open the terminal.

3. Navigate to the project folder:

   `cd StudentCourseAPI`

4. Start the application:

   `dotnet run`

5. Open the localhost address displayed in the terminal.

## Testing

I used Postman to test the API endpoints and verify the HTTP responses.

The tests included:

- GET all courses and GET by ID.
- POST to create a course.
- PUT to update a course.
- DELETE to remove a course.
- GET to search courses by instructor.
- Invalid course information returning HTTP 400.
- A nonexistent course ID returning HTTP 404.

Screenshots of the API requests and responses are included in the `screenshots` folder.

## Notes

The application stores course information in memory, so changes are reset when the server restarts.

This assignment helped me practice REST API development, CRUD operations, LINQ filtering, validation, and testing with Postman.
