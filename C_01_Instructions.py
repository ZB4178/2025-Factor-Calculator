# generates headings (eg: ----- heading -----)
def statement_generator(statement, decoration):
    print(f"\n{decoration * 5} {statement} {decoration * 5}")


# displays instructions
def instructions():
    statement_generator(statement="Instructions", decoration="-")

    print('''
Instructions For Factor Calculator
- Enter in a number at or below 1, and at or below 200
- Type xxx to stop, or enter a new number to keep using the calculator
    ''')


# main routine goes here

# display instructions if requested
want_instructions = input("Press <enter> to read the instructions "
                          "or any key to continue ")

if want_instructions == "":
    instructions()

print("Program continues")
