try:
    # Get book title
    title = input("Enter book title: ")

    # Check: title should contain only alphabets and spaces
    if not all(char.isalpha() or char.isspace() for char in title):
        raise ValueError("Error: Book title must contain only alphabets and spaces.")

    # Get publication year
    year = input("Enter publication year: ")

    # Check: year must be 4 digits and start with 19 or 20
    if len(year) != 4 or not year.isdigit() or not (year.startswith("19") or year.startswith("20")):
        raise ValueError("Error: Publication year must be a 4-digit number starting with 19 or 20.")

    print("Book details accepted successfully!")

except ValueError as e:
    print(e)

finally:
    print("Program execution completed.")
