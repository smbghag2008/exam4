

"""Data Analyzer and Transformer Program."""

dataset = []
dataset_summary = {}


def flatten_data(data):
    """Convert 1D or 2D list into a single 1D list."""

    values = []

    for item in data:
        if type(item) == list:
            for number in item:
                values.append(number)
        else:
            values.append(item)

    return values


def update_summary():
    """Update the global dataset summary."""

    global dataset_summary

    values = flatten_data(dataset)

    if len(values) > 0:
        dataset_summary = {
            "Total Elements": len(values),
            "Minimum": min(values),
            "Maximum": max(values),
            "Sum": sum(values),
            "Average": sum(values) / len(values)
        }


def input_data():
    """Take 1D or 2D data from the user."""

    global dataset

    print("\nChoose Data Input Option:")
    print("1. Enter 1D Array")
    print("2. Enter 2D Array")

    choice = input("\nEnter your choice: ")

    try:
        if choice == "1":
            values = input("Enter numbers separated by spaces:\n")
            dataset = list(map(int, values.split()))

        elif choice == "2":
            print("Enter rows separated by semicolon (;)")
            print("Example: 1 2 3; 4 5 6")

            values = input("Enter 2D array: ")
            rows = values.split(";")
            dataset = []

            for row in rows:
                numbers = list(map(int, row.split()))
                dataset.append(numbers)

        else:
            print("Invalid choice!")
            return

        if len(flatten_data(dataset)) == 0:
            print("Empty data is not allowed!")
            dataset = []
            return

        update_summary()
        print("\nData has been stored successfully!")

    except ValueError:
        print("Please enter valid integer values!")


def display_summary():
    """Display basic statistics using built-in functions."""

    values = flatten_data(dataset)

    if len(values) == 0:
        print("Please input data first!")
        return

    print("\nData Summary:")
    print("- Total elements:", len(values))
    print("- Minimum value:", min(values))
    print("- Maximum value:", max(values))
    print("- Sum of all values:", sum(values))
    print("- Average value:", round(sum(values) / len(values), 2))

    unique_values = []

    for number in values:
        if number not in unique_values:
            unique_values.append(number)

    duplicates = []

    for number in values:
        if values.count(number) > 1 and number not in duplicates:
            duplicates.append(number)

    print("\nUnique Values:", unique_values)
    print("Duplicate Values:", duplicates)

    if type(dataset[0]) == list:
        print("\n2D Array Grid:")

        for row in dataset:
            for number in row:
                print(number, end="\t")
            print()

    display_values(*values)

    update_summary()
    display_summary_kwargs(**dataset_summary)


def display_values(*args):
    """Accept and display multiple values using *args."""

    print("\nValues using *args:")

    for value in args:
        print(value, end=" ")

    print()


def display_summary_kwargs(**kwargs):
    """Display dataset characteristics using **kwargs."""

    print("\nDataset Characteristics:")

    for key, value in kwargs.items():
        print("-", key + ":", value)


def factorial(n):
    """Calculate factorial using recursion."""

    if n < 0:
        return None

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


def calculate_factorial():
    """Take a number and display its factorial."""

    try:
        number = int(input("\nEnter a number to calculate its factorial: "))

        if number < 0:
            print("Factorial is not possible for negative numbers.")
        else:
            print("Factorial of", number, "is:", factorial(number))

    except ValueError:
        print("Please enter a valid integer!")


def filter_data():
    """Filter and transform data using lambda, filter and map."""

    values = flatten_data(dataset)

    if len(values) == 0:
        print("Please input data first!")
        return

    try:
        threshold = int(input("\nEnter threshold value: "))

        filtered_data = list(filter(lambda x: x >= threshold, values))

        print("\nFiltered Data (values >= " + str(threshold) + "):")
        print(filtered_data)

        multiplier = int(input("\nEnter multiplier for map function: "))

        transformed_data = list(map(lambda x: x * multiplier, values))

        print("Transformed Data using map():")
        print(transformed_data)

    except ValueError:
        print("Please enter valid numbers!")


def sort_data():
    """Sort 1D data using sort() and 2D rows using sorted()."""

    if len(dataset) == 0:
        print("Please input data first!")
        return

    print("\nChoose Sorting Option:")
    print("1. Ascending")
    print("2. Descending")

    choice = input("Enter your choice: ")

    if choice not in ["1", "2"]:
        print("Invalid choice!")
        return

    reverse_order = (choice == "2")

    if type(dataset[0]) == list:
        print("\nSorted 2D Array using sorted():")

        sorted_data = []

        for row in dataset:
            sorted_row = sorted(row, reverse=reverse_order)
            sorted_data.append(sorted_row)

        for row in sorted_data:
            print(row)

    else:
        dataset.sort(reverse=reverse_order)
        update_summary()

        print("\nSorted Data:")
        print(dataset)


def display_statistics():
    """Return minimum, maximum, sum and average values."""

    values = flatten_data(dataset)

    if len(values) == 0:
        return None, None, 0, 0

    minimum = min(values)
    maximum = max(values)
    total = sum(values)
    average = total / len(values)

    return minimum, maximum, total, average


def show_statistics():
    """Display multiple statistics returned by a function."""

    if len(dataset) == 0:
        print("Please input data first!")
        return

    minimum, maximum, total, average = display_statistics()

    print("\nDataset Statistics:")
    print("- Minimum value:", minimum)
    print("- Maximum value:", maximum)
    print("- Sum of all values:", total)
    print("- Average value:", round(average, 2))


def show_menu():
    """Display the main menu with clear instructions."""

    print("\nWelcome to the Data Analyzer and Transformer Program")

    print("\nMain Menu:")
    print("1. Input Data")
    print("2. Display Data Summary (Built-in Functions)")
    print("3. Calculate Factorial (Recursion)")
    print("4. Filter Data by Threshold (Lambda Function)")
    print("5. Sort Data")
    print("6. Display Dataset Statistics (Return Multiple Values)")
    print("7. Exit Program")

    print("\nPlease choose an option from 1 to 7.")


def main():
    """Run the Data Analyzer and Transformer Program."""

    while True:
        show_menu()

        choice = input("\nPlease enter your choice: ")

        if choice == "1":
            input_data()

        elif choice == "2":
            display_summary()

        elif choice == "3":
            calculate_factorial()

        elif choice == "4":
            filter_data()

        elif choice == "5":
            sort_data()

        elif choice == "6":
            show_statistics()

        elif choice == "7":
            print("\nThank you for using the Data Analyzer and Transformer Program.")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")


main()

