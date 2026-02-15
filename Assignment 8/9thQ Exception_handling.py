# Q9: Write a Python program that reads a file and processes each line as an integer. If the
# conversion fails due to non-numeric data, use a nested try-except to handle the exception for that
# line without terminating the program.

def process_file(filename):

    try:

        with open(filename, 'r') as f:

            for line_number, line in enumerate(f, start=1):

                try:

                    number = int(line.strip())

                    print(f"line {line_number}: {number}")

                except ValueError as ve:

                    print(f"line{line_number}: Could not convert line to integer: {line.strip()}")

                except Exception as e:

                    print(f"line{line_number}: An unexpected error occurred: {e}")

    except FileNotFoundError:

        print(f"The file '{filename}' was not found.")

process_file('count_Line.txt')

process_file('count_Lines_and_Character.txt')

process_file('non_existent_file.txt')




