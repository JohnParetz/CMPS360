
# Assignment 4 - Student Course API

## Overview

This application was developed using C# and ASP.NET Core.
It allows users to view, add, update, and delete courses.
The front end was created using HTML, CSS, and JavaScript.

## How to Run

Make sure .NET 10 SDK is installed.

Open the terminal inside the StudentCourseAPI folder and run:

dotnet run --urls http://localhost:5050

Open http://localhost:5050 in your browser.

## API Endpoints

- GET /api/courses - Display all courses
- GET /api/courses/{id} - Display a specific course
- POST /api/courses - Add a course
- PUT /api/courses/{id} - Update a course
- DELETE /api/courses/{id} - Delete a course

## Example JSON

```json
{
    "code": "CMPS460",
    "title": "Mobile Application Development",
    "credits": 3,
    "instructor": "Professor Anderson"
}
```

## Testing

I tested the application using Postman and the web browser.

- GET requests (200)
- Creating a course (201)
- Updating a course (200)
- Deleting a course (204)
- Invalid input (400)
- Course not found (404)

I also tested adding, updating, deleting, and submitting invalid
course information directly through the front end.

Screenshots are provided as proof of testing.

## Notes

Course information is stored in memory and resets when the
server is restarted.
