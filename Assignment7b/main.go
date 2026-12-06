package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
	"unicode"
)

// Store booking information
type Booking struct {
	FirstName string
	LastName  string
	Email     string
	Tickets   int
}

// Get input from the user
func getInput(scanner *bufio.Scanner, message string) string {
	fmt.Print(message)

	if !scanner.Scan() {
		fmt.Println("\nInput closed.")
		os.Exit(0)
	}

	return strings.TrimSpace(scanner.Text())
}

// Validate booking information
func validateBooking(booking Booking, remaining int) string {
	if !validName(booking.FirstName) || !validName(booking.LastName) {
		return "Invalid first or last name."
	}

	email := strings.Split(booking.Email, "@")

	if len(email) != 2 || email[0] == "" || email[1] == "" ||
		strings.ContainsAny(booking.Email, " \t") {
		return "Invalid email address."
	}

	if booking.Tickets <= 0 {
		return "Enter a ticket quantity greater than zero."
	}

	if booking.Tickets > remaining {
		return "Not enough tickets available."
	}

	return ""
}

// Display all customer bookings
func showBookings(bookings []Booking) {
	fmt.Println("\nCurrent Bookings")
	fmt.Println("------------------------------")

	for i, booking := range bookings {
		fmt.Printf("%d. %s %s - %d tickets\n",
			i+1, booking.FirstName,
			booking.LastName, booking.Tickets)
	}
}

// Display the final report
func showReport(bookings []Booking, remaining int) {
	fmt.Println("\n==============================")
	fmt.Println("      Conference Report")
	fmt.Println("==============================")
	fmt.Println("Total Bookings:", len(bookings))
	fmt.Println("Tickets Sold:", 50-remaining)
	fmt.Println("Tickets Remaining:", remaining)
	fmt.Println("==============================")
}

// Validate customer name
func validName(name string) bool {
	if strings.TrimSpace(name) == "" {
		return false
	}

	hasLetter := false

	for _, character := range name {
		if unicode.IsLetter(character) {
			hasLetter = true
		} else if character != ' ' && character != '-' && character != '\'' {
			return false
		}
	}

	return hasLetter
}

func main() {
	scanner := bufio.NewScanner(os.Stdin)

	remaining := 50
	bookings := []Booking{}

	// Conference sessions
	sessions := [3]string{
		"Software Development",
		"Database Management",
		"Artificial Intelligence",
	}

	fmt.Println("==============================")
	fmt.Println("     Bison Up Conference")
	fmt.Println("==============================")

	fmt.Println("\nAvailable Sessions:")

	for i, session := range sessions {
		fmt.Printf("%d. %s\n", i+1, session)
	}

	// Collect customer bookings
	for remaining > 0 {
		fmt.Println("\nAvailable Tickets:", remaining)

		// Get and validate first name
		firstName := getInput(scanner, "First Name: ")

		for !validName(firstName) {
			fmt.Println("Invalid first name. Please enter a valid name.")
			firstName = getInput(scanner, "First Name: ")
		}

		// Get and validate last name
		lastName := getInput(scanner, "Last Name: ")

		for !validName(lastName) {
			fmt.Println("Invalid last name. Please enter a valid name.")
			lastName = getInput(scanner, "Last Name: ")
		}

		// Get and validate email
		email := getInput(scanner, "Email: ")

		for {
			parts := strings.Split(email, "@")

			if len(parts) == 2 && parts[0] != "" && parts[1] != "" &&
				!strings.ContainsAny(email, " \t") {
				break
			}

			fmt.Println("Invalid email address.")
			email = getInput(scanner, "Email: ")
		}

		// Get and validate ticket quantity
		var tickets int

		for {
			input := getInput(scanner, "Number of Tickets: ")
			quantity, err := strconv.Atoi(input)

			if err != nil {
				fmt.Println("Please enter a valid number.")
			} else if quantity <= 0 {
				fmt.Println("Ticket quantity must be greater than zero.")
			} else if quantity > remaining {
				fmt.Println("Not enough tickets available.")
			} else {
				tickets = quantity
				break
			}
		}

		booking := Booking{
			FirstName: firstName,
			LastName:  lastName,
			Email:     email,
			Tickets:   tickets,
		}

		// Validate customer information
		message := validateBooking(booking, remaining)

		if message != "" {
			fmt.Println(message)
			fmt.Println("Please try again.")
			continue
		}

		// Update bookings and available tickets
		bookings = append(bookings, booking)
		remaining -= tickets

		// Display booking confirmation
		fmt.Println("\n==============================")
		fmt.Println("     Booking Confirmation")
		fmt.Println("==============================")
		fmt.Println("Customer:", firstName, lastName)
		fmt.Println("Email:", email)
		fmt.Println("Tickets Booked:", tickets)
		fmt.Println("Tickets Remaining:", remaining)
		fmt.Println("==============================")

		showBookings(bookings)

		// Check if tickets are sold out
		if remaining == 0 {
			fmt.Println("\nAll tickets have been sold!")
			break
		}

		// Ask if the user wants another booking
		choice := getInput(scanner, "\nBook another reservation? (y/n): ")

		for choice != "y" && choice != "n" {
			choice = getInput(scanner, "Please enter y or n: ")
		}

		if choice == "n" {
			break
		}
	}

	showReport(bookings, remaining)
}
