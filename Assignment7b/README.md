
# Assignment 7b - Conference Ticket Booking System

## Overview

This application was developed using Go for the Bison Up Conference.
It allows customers to book tickets, displays booking confirmations,
and keeps track of available tickets and customer reservations.

## How to Run

Make sure Go is installed on your computer.

Open the terminal inside the Assignment7b folder and run:

go run .

## Features

- Displays three available conference sessions.
- Starts with 50 available tickets.
- Stores customer information using structs and slices.
- Validates customer names, email addresses, and ticket quantities.
- Allows users to correct invalid input.
- Supports multiple customer bookings.
- Updates the remaining ticket inventory.
- Displays a final report when the user exits or tickets sell out.

## Testing

I tested the application using the following scenarios:

- Successful and multiple bookings.
- Empty and numeric customer names.
- Invalid email addresses.
- Nonnumeric ticket quantities.
- Zero and negative ticket quantities.
- Requests exceeding available tickets.
- Selling all available tickets.
- Exiting the application and displaying the final report.

Screenshots are provided as proof of testing.

## Technologies Used

- Go
- Visual Studio Code
- GitHub
