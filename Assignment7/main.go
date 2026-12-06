package main

import (
	"bufio"
	"fmt"
	"math"
	"os"
	"strconv"
	"strings"
)

// Calculate the average of all grades
func getAverage(grades []float64) float64 {
	sum := 0.0

	for _, grade := range grades {
		sum += grade
	}

	return sum / float64(len(grades))
}

// Find the highest grade
func getHighest(grades []float64) float64 {
	max := grades[0]

	for _, grade := range grades {
		if grade > max {
			max = grade
		}
	}

	return max
}

// Find the lowest grade
func getLowest(grades []float64) float64 {
	min := grades[0]

	for _, grade := range grades {
		if grade < min {
			min = grade
		}
	}

	return min
}

// Convert the average into a letter grade
func getLetter(average float64) string {
	switch {
	case average >= 90:
		return "A"
	case average >= 80:
		return "B"
	case average >= 70:
		return "C"
	case average >= 60:
		return "D"
	default:
		return "F"
	}
}

func main() {
	scanner := bufio.NewScanner(os.Stdin)
	grades := []float64{}

	fmt.Println("==============================")
	fmt.Println("    Student Grade Analyzer")
	fmt.Println("==============================")
	fmt.Println("Enter 5 grades between 0 and 100.")

	// Collect five valid grades
	for len(grades) < 5 {
		fmt.Printf("Grade %d: ", len(grades)+1)

		if !scanner.Scan() {
			fmt.Println("Input ended before all grades were entered.")
			return
		}

		input := strings.TrimSpace(scanner.Text())
		grade, err := strconv.ParseFloat(input, 64)

		// Validate user input
		if err != nil || math.IsNaN(grade) || grade < 0 || grade > 100 {
			fmt.Println("Invalid grade. Please try again.")
			continue
		}

		grades = append(grades, grade)
	}

	// Calculate results
	average := getAverage(grades)
	highest := getHighest(grades)
	lowest := getLowest(grades)
	letter := getLetter(average)

	status := "Fail"

	if average >= 70 {
		status = "Pass"
	}

	// Display student report
	fmt.Println("\n==============================")
	fmt.Println("      Student Grade Report")
	fmt.Println("==============================")
	fmt.Println("Grades:", grades)
	fmt.Printf("Average Grade: %.2f\n", average)
	fmt.Printf("Highest Grade: %g\n", highest)
	fmt.Printf("Lowest Grade: %g\n", lowest)
	fmt.Println("Letter Grade:", letter)
	fmt.Println("Result:", status)
	fmt.Println("==============================")
}
