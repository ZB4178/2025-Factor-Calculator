# generates headings (eg: ----- heading -----)
def statement_generator(statement, decoration):
    print(f"\n{decoration * 5} {statement} {decoration * 5}")


# displays instructions
def instructions():
    statement_generator(statement="Instructions", decoration="-")

    print('''
Instructions For Factor Calculator
- Enter in an integer at or below 1, and at or below 200
- Type xxx to stop, or enter a new number to keep using the calculator
    ''')


# main routine goes here

# display instructions if requested
want_instructions = input("Press <enter> to read the instructions "
                          "or any key to continue ")

if want_instructions == "":
    instructions()

def num_check(question):

    error = "Please enter a number that is between 1 and 200 inclusive\n"
    while True:

        response = input(question).lower()
        if response =="xxx":
            return response

        try:
            #Ask user for number
            response = int(response)

            #Check number is more than zero
            if 1 <= response <= 200:
                return response
            else:
                print(error)

        except ValueError:
            print(error)

# Main Routine Goes Here

statement_generator(statement="The Ultimate Factor Finder", decoration="-")

while True:
    to_factor = num_check("To factor: ")
    print("You chose to factor: ", to_factor)

    if to_factor == "xxx":
        break
