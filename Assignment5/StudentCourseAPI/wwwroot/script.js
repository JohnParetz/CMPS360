
const apiUrl = "/api/courses";

let editingId = null;

const courseForm = document.getElementById("courseForm");
const courseTable = document.getElementById("courseTable");

// GET - Load all courses
// GET - Load all courses
async function loadCourses() {
    try {
        const response = await fetch(apiUrl);

        if (!response.ok) {
            throw new Error("Could not load courses.");
        }

        const courses = await response.json();

        displayCourses(courses);

    } catch (error) {
        showMessage(error.message, false);
    }
}

// Display courses in the table
function displayCourses(courses) {

    courseTable.innerHTML = "";

    courses.forEach(course => {

        const row = document.createElement("tr");

        const values = [
            course.id,
            course.code,
            course.title,
            course.credits,
            course.instructor
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        // Edit button
        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.className = "edit";
        editButton.onclick = () => editCourse(course.id);

        // Delete button
        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.className = "delete";
        deleteButton.onclick = () => deleteCourse(course.id);

        const actions = document.createElement("td");

        actions.appendChild(editButton);
        actions.appendChild(deleteButton);

        row.appendChild(actions);
        courseTable.appendChild(row);
    });

    updateStatistics(courses);
}

// Update summary cards
function updateStatistics(courses) {

    let total = 0;

    courses.forEach(course => {
        total += course.credits;
    });

    let average = courses.length > 0
        ? (total / courses.length).toFixed(1)
        : 0;

    document.getElementById("totalCourses").textContent =
        courses.length;

    document.getElementById("totalCredits").textContent =
        total;

    document.getElementById("averageCredits").textContent =
        average;
}

// POST and PUT - Save a course
courseForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const course = {
        code: document.getElementById("code").value.trim(),
        title: document.getElementById("title").value.trim(),
        credits: Number(document.getElementById("credits").value),
        instructor: document.getElementById("instructor").value.trim()
    };

    let method = "POST";
    let url = apiUrl;

    if (editingId !== null) {
        method = "PUT";
        url = `${apiUrl}/${editingId}`;
    }

    try {
        const response = await fetch(url, {
            method: method,
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(course)
        });

        if (!response.ok) {
            const error = await response.json().catch(() => ({}));

            showMessage(
                error.message || "Could not save course.",
                false
            );

            return;
        }

        if (method === "POST") {
            showMessage(
                `Course created successfully! HTTP ${response.status}`,
                true
            );
        } else {
            showMessage(
                `Course updated successfully! HTTP ${response.status}`,
                true
            );
        }

        resetForm();
        await loadCourses();

    } catch (error) {
        showMessage("Could not connect to the server.", false);
    }
});

// GET by ID - Load a course for editing
async function editCourse(id) {

    try {
        const response = await fetch(`${apiUrl}/${id}`);

        if (!response.ok) {
            showMessage("Course not found.", false);
            return;
        }

        const course = await response.json();

        editingId = course.id;

        document.getElementById("code").value = course.code;
        document.getElementById("title").value = course.title;
        document.getElementById("credits").value = course.credits;
        document.getElementById("instructor").value = course.instructor;

        document.getElementById("formTitle").textContent =
            "Edit Course";

        document.getElementById("saveButton").textContent =
            "Update Course";

        courseForm.scrollIntoView({ behavior: "smooth" });

    } catch (error) {
        showMessage("Could not load course.", false);
    }
}

// DELETE - Remove a course
async function deleteCourse(id) {

    if (!confirm("Are you sure you want to delete this course?")) {
        return;
    }

    try {
        const response = await fetch(`${apiUrl}/${id}`, {
            method: "DELETE"
        });

        if (!response.ok) {
            showMessage("Could not delete course.", false);
            return;
        }

        if (editingId === id) {
            resetForm();
        }

        showMessage(
            `Course deleted successfully! HTTP ${response.status}`,
            true
        );

        await loadCourses();

    } catch (error) {
        showMessage("Could not connect to the server.", false);
    }
}

// Reset course form
function resetForm() {

    editingId = null;

    courseForm.reset();

    document.getElementById("formTitle").textContent =
        "Add a New Course";

    document.getElementById("saveButton").textContent =
        "Create Course";
}

// Display success or error messages
function showMessage(text, success) {

    const message = document.getElementById("message");

    message.textContent = text;
    message.style.color = success ? "green" : "red";
}

// Search for courses by instructor
async function searchCourses() {
    const name = document.getElementById("searchInstructor").value.trim();

    if (name === "") {
        loadCourses();
        return;
    }

    try {
        const response = await fetch(
            `/api/courses/instructor/${encodeURIComponent(name)}`
        );

        if (response.status === 404) {
            displayCourses([]);
            showMessage("No courses found for that instructor.", false);
            return;
        }

        if (!response.ok) {
            throw new Error("Unable to search courses.");
        }

        const courses = await response.json();
        displayCourses(courses);

    } catch (error) {
        document.getElementById("message").textContent =
            "Error searching courses.";
    }
}

// Reset search and display all courses
function clearSearch() {
    document.getElementById("searchInstructor").value = "";
    loadCourses();
}

// Load courses when the page opens
loadCourses();
