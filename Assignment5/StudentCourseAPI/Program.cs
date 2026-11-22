
var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

// Allow the server to display the website
app.UseDefaultFiles();
app.UseStaticFiles();

// Sample courses stored in memory
List<Course> courses = new List<Course>()
{
    new Course { Id = 1, Code = "CMPS160", Title = "Intro to Programming", Credits = 3, Instructor = "Professor Wilson" },
    new Course { Id = 2, Code = "CMPS260", Title = "Data Structures", Credits = 3, Instructor = "Professor Smith" },
    new Course { Id = 3, Code = "CMPS360", Title = "Java Programming", Credits = 3, Instructor = "Professor Jones" },
    new Course { Id = 4, Code = "MATH210", Title = "Calculus I", Credits = 4, Instructor = "Professor Johnson" },
    new Course { Id = 5, Code = "CMPS410", Title = "Database Systems", Credits = 3, Instructor = "Professor Davis" }
};

// Retrieve all available courses
app.MapGet("/api/courses", () =>
{
    return Results.Ok(courses);
});

// Search for an individual course using its ID
app.MapGet("/api/courses/{id}", (int id) =>
{
    Course? selectedCourse = courses.FirstOrDefault(c => c.Id == id);

    if (selectedCourse != null)
    {
        return Results.Ok(selectedCourse);
    }
    else
    {
        return Results.NotFound(new { message = "No course was found with ID " + id });
    }
});

// Search for courses by instructor name
app.MapGet("/api/courses/instructor/{name}", (string name) =>
{
    var matchingCourses = courses
        .Where(c => c.Instructor.Contains(name, StringComparison.OrdinalIgnoreCase))
        .ToList();

    if (matchingCourses.Count == 0)
    {
        return Results.NotFound(new
        {
            message = "No courses found for instructor: " + name
        });
    }

    return Results.Ok(matchingCourses);
});

// ID for the next course
int nextId = 6;

// Add a new course
app.MapPost("/api/courses", (Course course) =>
{
    if (!IsValidCourse(course))
    {
        return Results.BadRequest(new
        {
            message = "Complete all fields and enter credits between 1 and 6."
        });
    }

    course.Id = nextId++;
    courses.Add(course);

    return Results.Created($"/api/courses/{course.Id}", course);
});

// Update an existing course
app.MapPut("/api/courses/{id}", (int id, Course updatedCourse) =>
{
    Course? selectedCourse = courses.FirstOrDefault(c => c.Id == id);

    if (selectedCourse == null)
    {
        return Results.NotFound(new { message = "Course not found." });
    }

    if (!IsValidCourse(updatedCourse))
    {
        return Results.BadRequest(new { message = "Invalid course information." });
    }

    selectedCourse.Code = updatedCourse.Code;
    selectedCourse.Title = updatedCourse.Title;
    selectedCourse.Credits = updatedCourse.Credits;
    selectedCourse.Instructor = updatedCourse.Instructor;

    return Results.Ok(selectedCourse);
});

// Remove a course from the list
app.MapDelete("/api/courses/{id}", (int id) =>
{
    Course? selectedCourse = courses.FirstOrDefault(c => c.Id == id);

    if (selectedCourse == null)
    {
        return Results.NotFound(new { message = "Course not found." });
    }

    courses.Remove(selectedCourse);

    return Results.NoContent();
});

// Validate course information
bool IsValidCourse(Course course)
{
    return !string.IsNullOrWhiteSpace(course.Code)
        && !string.IsNullOrWhiteSpace(course.Title)
        && !string.IsNullOrWhiteSpace(course.Instructor)
        && course.Credits >= 1
        && course.Credits <= 6;
}

// Start the web server
app.Run();
