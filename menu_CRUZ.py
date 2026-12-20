#Interactive Menu Finals Project
import os

def show_menu():
    print("═════════════════════════════════════════════════")
    print("\n              PYTHON FUNDAMENTALS")
    print("         THE INTERACTIVE MENU PROGRAM")
    print("\n═════════════════════════════════════════════════")
    print("\n            Are you ready to learn?")
    print("    If yes, pick any numbers you wish to visit")
    print("\n1. Print Statements")
    print("2. Variables")
    print("3. Operators")
    print("4. Conditionals")
    print("5. Loops")
    print("6. Lists")
    print("7. Functions")
    print("8. Exit")
    print("\n═════════════════════════════════════════════════")

def main_menu():
    # runs once
    os.system("cls")
    name = input("Welcome to Python Fundamentals Menu! First of all, what's your name? ---> ").strip()
    print("\n════════════════════════════════════════════════════════════════════════════════════")
    print(f"\n          A pleasure to have you here traveler from afar, {name}!")
    print("\n════════════════════════════════════════════════════════════════════════════════════")
    input("\nPress Enter to continue to the menu...")

    while True:
        os.system("cls")
        show_menu()
        option = input("Enter your selected option (1-8): ")

        if option == "1":
            print_statements_program()
        elif option == "2":
            variables_program()
        elif option == "3":
            operators_program()
        elif option == "4":
            conditionals_program()
        elif option == "5":
            loops_program()
        elif option == "6":
            lists_program()
        elif option == "7":
            functions_program()
        elif option == "8":
            print("Thank you for using the Interactive Menu Final Project!")
            break

#Menus

def print_statements_menu():
    print("\n══════════════════════════════════════════")
    print("\n          PRINT STATEMENTS MENU")
    print("\n══════════════════════════════════════════")
    print("1. Printing Statements")
    print("2. Escape Sequences")
    print("3. Printing With Variables")
    print("4. Printing Multiple Lines")
    print("5. Back To Main Menu")
    print("\n══════════════════════════════════════════")
    print()

def variables_menu():
    print("\n══════════════════════════════════════════")
    print("\n           VARIABLES MENU")
    print("\n══════════════════════════════════════════")
    print("1. What is variables?")
    print("2. Strings")
    print("3. Integers")
    print("4. Float")
    print("5. Boolean")
    print("6. Back To Main Menu")
    print("\n══════════════════════════════════════════")
    print()

def operators_menu():
    print("\n══════════════════════════════════════════")
    print("\n           OPERATORS MENU")
    print("\n══════════════════════════════════════════")
    print("1. Arithmetic Operators")
    print("2. Relational Operators")
    print("3. Assignment Operators")
    print("4. Logical Operators")
    print("5. Back To Main Menu")
    print("\n══════════════════════════════════════════")
    print()

def conditionals_menu():
    print("\n══════════════════════════════════════════")
    print("\n          CONDITIONALS MENU")
    print("\n══════════════════════════════════════════")
    print("1. What is conditionals?")
    print("2. The If Statement")
    print("3. Basic If-Else Statement")
    print("4. Elif Statement")
    print("5. If-Elif-Else Statement")
    print("6. Back To Main Menu")
    print("\n══════════════════════════════════════════")
    print()

def loops_menu():
    print("\n══════════════════════════════════════════")
    print("\n              LOOPS MENU")
    print("\n══════════════════════════════════════════")
    print("1. For Loop")
    print("2. While Loop")
    print("3. Break Statement")
    print("4. Continue Statement")
    print("5. Back To Main Menu")
    print("\n══════════════════════════════════════════")
    print()

def lists_menu():
    print("\n══════════════════════════════════════════")
    print("\n               LISTS MENU")
    print("\n══════════════════════════════════════════")
    print("1. Creating Lists")
    print("2. Accessing List Elements")
    print("3. Modifying Lists")
    print("4. Slicing Lists")
    print("5. Dictionary Lists")
    print("6. Back To Main Menu")
    print("\n══════════════════════════════════════════")
    print()

def functions_menu():
    print("\n══════════════════════════════════════════")
    print("\n           FUNCTIONS MENU")
    print("\n══════════════════════════════════════════")
    print("1. Defining Functions")
    print("2. Parameters and Arguments")
    print("3. The Return Statements")
    print("4. Back To Main Menu")
    print("\n══════════════════════════════════════════")
    print()

#print statements program

def print_statements_program():
    while True:
        os.system("cls")
        print_statements_menu()
        option = input("Enter your selected option (1-4): ")
        os.system("cls")

        if option == "1":
            print("\n══════════════════════════════════════════")
            print("\n          |||Print Statement|||")
            print("\n══════════════════════════════════════════")
            print("Type print(), then put your message inside the quotes.")
            print("\nExample:")
            print('\nprint("Hello, World!")')
            print("\nOutput: Hello, World!")
            print("\n══════════════════════════════════════════")
            print("\nHere's the other example:")
            print('\nprint("My name is Paul!")')
            print("\nOutput: My name is Paul!")
            print("\n══════════════════════════════════════════")
            print("\nWhat if we use numbers to print statements?")
            print("\nIt's the same as using words to print statements, \nbut we will be using numbers instead.")
            print("Here's how...")
            print('\nEx. 1')
            print('\nprint("10")')
            print("\nOutput: 10")
            print("\n══════════════════════════════════════════")
            print('\nEx. 2')
            print('\nprint("5 + 5")')
            print("\nOutput: 10")
            print("\n══════════════════════════════════════════")
            print("\nOf course, this can be done using other operations \nlike substraction, multiplication and division.")
            print('\nExample using subtraction:')
            print('\nprint("5 - 5")')
            print("\nOutput: 0")
            print("\n══════════════════════════════════════════")
            print('\nExample using multiplication:')
            print('\nprint("15 * 5')
            print("\nOutput: 5")
            print("\n══════════════════════════════════════════")
            print('\nExample using division:')
            print('\nprint("50 / 10")')
            print("\nOutput: 5.0")
            print("\n══════════════════════════════════════════")

        elif option == "2":
            print("\n══════════════════════════════════════════")
            print("\n       |||Escape Sequences|||")
            print("\n══════════════════════════════════════════")
            print("An escape sequence is a backslash followed by a character, used inside a string to \nrepresent something that's hard to type or would otherwise break the string.")
            print("\nEscape Sequences:")
            print("\\n - new line")
            print("\\t - tab space")
            print("\\r - carriage return / deprecated (obselete)")
            print("\\b - backspace")
            print("\\ - insert slash")
            print('\\" - insert double quotation')
            print("\nAn example using escape sequences in string:")
            print('phrase = "\\t\\t\\t\\t\\t\\tHi, I am Ella. \\n\\t\\t\\t\\t\\tI like Oikawa and \\n\\t\\t\\t\\t\\t\\"Scaramouche.\\""')
            print("print(phrase)")
            print("\nOutput:")
            print("						Hi, I'm Ella. ")
            print("					I like Oikawa and ")
            print('					"Scaramouche."')
            print("\n══════════════════════════════════════════")
            
        elif option == "3":
            print("\n══════════════════════════════════════════")
            print("\n      |||Print with Variables|||")
            print("\n══════════════════════════════════════════")
            print("First, we should be able to know what's a variables in python.")
            print("\nPrinting variables means using print() to show the value stored inside a variable, \ninstead of typing the value directly.")
            print("\nIn a very short definition, a variable is a name that holds a value:")
            print("\nFor printing variables, \nlet's look at the example below.")
            print("\nExample:")
            print('\nname = "Kyryll Chudomirovich Flins"')
            print('print("Hello,", name)')
            print("\nOutput: \nHello, Kyryll Chudomirovich Flins")
            print("\nTo better understand how variables works in python, \nyou can search it up later choosing the Variables Menu.")
            print("\n══════════════════════════════════════════")

        elif option == "4":
            print("\n══════════════════════════════════════════")
            print("\n      |||Print Multiple Lines|||")
            print("\n══════════════════════════════════════════")
            print('\nprint("Roses are red,')
            print("The sky is blue,")
            print('I am learning Python")')
            print("Output: \nSyntaxError: unterminated string literal (detected at line 1)")
            print("\nPrinting multiple lines doesn't work like this, in order for us to succesfully print multiple lines \nputting the words you want to print inside three quotation marks will make it print in multiples lines.")
            print("\nHere's how to do it:")
            print('\nprint("""My name is Ella,')
            print("BSIT 1B student,")
            print('and I am learning Python""")')
            print("\nOutput: \nMy name is Ella, \nBSIT 1B student, \nand I am learning Python")
            print("\n══════════════════════════════════════════")
            print("\nAnother example:")
            print('\nprint("""Throughout heaven and earth,')
            print("I alone am the honored one.")
            print('-Satoru Gojo""")')
            print("\nOutput: \nThroughout heaven and earth, \nI alone am the honored one. \n-Satoru Gojo")
            print("\n══════════════════════════════════════════")

        elif option == "5":
            break

        else:
            print("You can choose from 1-5 ONLY!!")

        input("\nPress Enter to continue...")

#variables program

def variables_program():
    while True:
        os.system("cls")
        variables_menu()
        option = input("Enter your selected option (1-6): ")
        os.system("cls")

        if option == "1":
            print("\n══════════════════════════════════════════")
            print("\n       |||What is Variables?|||")
            print("\n══════════════════════════════════════════")
            print("In Python, a variable is a named container (or label) used to store \ndata values in memory so you can reuse or change them later in your code.")
            print("\nYou create a variable by giving it a name and assigning a value to it using the equals sign (=):")
            print("\nExample:")
            print("player_name = Aether")
            print("level = AR60")
            print("\n══════════════════════════════════════════")

        elif option == "2":
            print("\n══════════════════════════════════════════")
            print("\n           |||Strings|||")
            print("\n══════════════════════════════════════════")
            print("A string is a text. You create one by giving a name a value wrapped in quotes:")
            print("\nExample:")
            print('\nname = "Aether"')
            print("print(name)")
            print("\nOutput: \nAether")
            print("\n══════════════════════════════════════════")
            print("Another Example:")
            print('\nusername = "123ikawlangsapatna"')
            print('password = "mahalparinkita"')
            print('\nprint("My username is", username)')
            print('print("My password is", password)')
            print("\nOutput: \nMy username is 123ikawlangsapatna")
            print("My password is mahalparinkita")
            print("\nInstead of typing what you want to print again and again, \nstring variables let you make it easier by only typing the string")
            print("\n══════════════════════════════════════════")

        elif option == "3":
            print("\n══════════════════════════════════════════")
            print("\n           |||Integers|||")
            print("\n══════════════════════════════════════════")
            print("An integer variable is a variable that stores a whole number (no decimal point). \nUnlike in strings, you won't need the value wrapped in quotes.")
            print("\nExample:")
            print("\nage = 22")
            print("h8 = 164")
            print("w8 = 60")
            print("bday = 12")
            print('\nprint("My age is", age)')
            print('print("My height is", h8)')
            print('print("My weight is", w8)')
            print('print("My birthdate is", bday)')
            print("\nOutput: \nMy age is 22 \nMy height is 164 \nMy weight is 60 \nMy birthdate is 12")
            print("\n══════════════════════════════════════════")

        elif option == "4":
            print("\n══════════════════════════════════════════")
            print("\n              |||Float|||")
            print("\n══════════════════════════════════════════")
            print("A float is a number with a decimal point.")
            print("\nExample:")
            print("\ntemp = 35.6")
            print("speed = 12.8")
            print("pi = 3.14159")
            print("\nprint(temp)")
            print("print(speed)")
            print("print(pi)")
            print("\nOutput: \n35.6 \n12.8 \n3.14159")
            print("\n══════════════════════════════════════════")

        elif option == "5":
            print("\n══════════════════════════════════════════")
            print("\n              |||Boolean|||")
            print("\n══════════════════════════════════════════")
            print("A boolean (type bool) is a value that is either True or False. \nIt's used for yes/no decisions in your program.")
            print("True and False must be capitalized and not wrapped in quotes. With quotes, they become strings:")
            print("\na = True      # bool")
            print('b = "True"    # str')
            print("\nExample:")
            print('\nisHungry = True')
            print("isThief = False")
            print('\nprint("Is Jeorge hungry?", isHungry)')
            print('print("Is Mae the thief?", isThief)')
            print("\nOutput: \nTrue \nFalse")
            print("\n══════════════════════════════════════════")
            print("\nComparison:")
            print("\nage = 22")
            print("\nprint(age > 18)")
            print("print(age < 18)")
            print("print(age == 22)")
            print("\nOutput: \nTrue \nFalse \nTrue")
            print("\n══════════════════════════════════════════")

        elif option == "6":
            break

        else:
            print("You can choose from 1-6 ONLY!!")

        input("\nPress Enter to continue...")

#operators program

def operators_program():
    while True:
        os.system("cls")
        operators_menu()
        option = input("Enter your selected option (1-4): ")
        os.system("cls")

        if option == "1":
            print("\n══════════════════════════════════════════")
            print("\n       |||Arithmetic Operators|||")
            print("\n══════════════════════════════════════════")
            print("\nWhat is Arithmetic?")
            print("Arithmetic is the branch of mathematics that deals with numbers and basic calculations—mainly addition, \nsubtraction, multiplication, and division. In a broader sense, it also covers \nexponents, roots, logarithms, fractions, decimals, and percentages.")
            print("\nBut in Python, the arithmetic operators we are gonna use is the \naddition, subtraction, multiplication, division, modulus and exponent.")
            print("\nExample:")
            print("\na = 20")
            print("b = 8")
            print("print(a + b)")
            print("print(a - b)")
            print("print(a * b)")
            print("print(a / b)")
            print("print(a % b)")
            print("print(a ** b)")
            print("\nOutput: \n28 \n12 \n160 \n2.5 \n4 \n25600000000")
            print("\n══════════════════════════════════════════")
            print("\nHere's an interactive example:")
            print("(you can type any number you want)")
                        
            a = int(input("\nChoose a number--> "))       #this is an interactive code
            b = int(input("Choose a number--> "))
                        
            print(a + b)
            print(a - b)
            print(a * b)
            print(a / b)
            print(a % b)
            print(a ** b)

            input("\nPress Enter to continue...")

            print("\n══════════════════════════════════════════")
            print("\nOr we can also do it like this in a form of string:")
            print("Example:")
            print("\na = 20")
            print("b = 8")
            print("sum = a + b")
            print("diff = a - b")
            print("multiply = a * b")
            print("divide = a / b")
            print("modulus = a % b")
            print("dividend = a ** b")
            print('\nprint("The sum of ",a," and", b," is",sum) \nprint("The difference of ",a," and", b," is",diff) \nprint("The product of ",a," and", b," is",multiply) \nprint("The dividend of ",a," and", b," is",divide) \nprint("The modulus of ",a," and", b," is",modulus) \nprint("The exponent of ",a," and", b," is",exponent)')
            print("\nOutput:")
            print("The sum of  20  and 8  is 28")
            print("The difference of  20  and 8  is 12")
            print("The product of  20  and 8  is 160")
            print("The dividend of  20  and 8  is 2.5")
            print("The modulus of  20  and 8  is 4")
            print("The exponent of  20  and 8  is 25600000000")
            print("\n══════════════════════════════════════════")

        elif option == "2":
            print("\n══════════════════════════════════════════")
            print("\n       |||Relational Operators|||")
            print("\n══════════════════════════════════════════")
            print("Relational operators (also called comparison operators) \ncompare two values and give back a boolean: True or False.")
            print("== equal, \n!= not equal, \n> greater than, \n< less than")
            print("\nExample:")
            print("\nx = 20")
            print("y = 40")
            print("print(x == y)")
            print("print(x != y)")
            print("print(x > y)")
            print("print(x < y)")
            print("\nOutput:\n\nFalse\nTrue\nFalse\nTrue")
            print("\n══════════════════════════════════════════")
            print("\nHere's an interactive example:")
            print("(you can type any number you want)")

            x = input("\nChoose a number--> ")      #this is an interactive code
            y = input("Choose a number--> ")

            print(x==y)
            print(x!=y)
            print(x>y)
            print(x<y)
            print("\n══════════════════════════════════════════")

        elif option == "3":
            print("\n══════════════════════════════════════════")
            print("\n      |||Assignment Operators|||")
            print("\n══════════════════════════════════════════")
            print("\nWhat is Assignment Operators?")
            print("Assignment operators in Python store values in variables and \nupdate them using shorthand math or bitwise operations.")
            print("\nExample:")
            print("total = 7")
            print('\ny = eval(input("enter any number --> "))')
            print("total += y")
            print('\nz = eval(input("enter any number --> "))')
            print("total += z")
            print('\nb = eval(input("enter any number --> "))')
            print("total += b")
            print('\nr = eval(input("enter any number --> "))')
            print("total += r")
            print('\nt = eval(input("enter any number --> "))')
            print("total -= t")
            print('\na = eval(input("enter any number --> "))')
            print("total -= a")
            print('\nf = eval(input("enter any number --> "))')
            print("total -= f")
            print('\ng = eval(input("enter any number --> "))')
            print("total *= g")
            print('\nl = eval(input("enter any number --> "))')
            print("total *= l")
            print('\nm = eval(input("enter any number --> "))')
            print("total /= m")
            print('\nprint("Current Total is --> ", total)')
            print("\n══════════════════════════════════════════")
            print("\nHere's an interactive example:")
            print("(you can type any number you want 10x to know the results)")

            total = 7  #this is an interactive code

            y = eval(input("enter any number --> "))
            total += y

            z = eval(input("enter any number --> "))
            total += z

            b = eval(input("enter any number --> "))
            total += b

            r = eval(input("enter any number --> "))
            total += r

            t = eval(input("enter any number --> "))
            total -= t

            a = eval(input("enter any number --> "))
            total -= a

            f = eval(input("enter any number --> "))
            total -= f

            g = eval(input("enter any number --> "))
            total *= g

            l = eval(input("enter any number --> "))
            total *= l

            m = eval(input("enter any number --> "))
            total /= m

            print("Current Total is --> ", total)

            input("\nPress Enter to continue...")

            print("\n══════════════════════════════════════════")
            print("Assignment operators can be also used in string (text)")
            print('\nhobbies = ""')
            print('\nh = input("What are your hobbies ? ---> ")')
            print('hobbies += h + ", "')
            print('\nh = input("What else ? ---> ")')
            print('hobbies += h + ", "')
            print('\nh = input("What else ? ---> ")')
            print('hobbies += h + ", "')
            print('\nh = input("What else ? ---> ")')
            print('hobbies += h + ", "')
            print('\nh = input("What else ? ---> ")')
            print('hobbies += h + ". "')
            print('\nprint("My hobbies are {", hobbies ,"}")')
            print("\n══════════════════════════════════════════")
            print("\nHere's an interactive example:")
            print("(you can type any hobbies you want 5x to know the results)")

            hobbies = ""        #this is an interactive code

            h = input("What are your hobbies ? ---> ")
            hobbies += h + ", "

            h = input("What else ? ---> ")
            hobbies += h + ", "

            h = input("What else ? ---> ")
            hobbies += h + ", "

            h = input("What else ? ---> ")
            hobbies += h + ", "

            h = input("What else ? ---> ")
            hobbies += h + ". "

            print("My hobbies are {", hobbies ,"}")
            print("\n══════════════════════════════════════════")


        elif option == "4":
            print("\n══════════════════════════════════════════")
            print("\n         |||Logical Operators|||")
            print("\n══════════════════════════════════════════")
            print("\nLogical operators combine conditions.")
            print("They are: and, or, not")
            print("\nand  -> True only if BOTH conditions are True")
            print("or   -> True if AT LEAST ONE condition is True")
            print("not  -> flips True to False, and False to True")
            print("\nExample:")
            print("\nage = 20")
            print("has_id = True")
            print("\nprint(age >= 18 and has_id)")
            print("print(age < 13 or age > 60)")
            print("print(not has_id)")
            print("\nOutput:")
            print("True")
            print("False")
            print("False")
            print("\n══════════════════════════════════════════")

        elif option == "5":
            break

        else:
            print("You can choose from 1-4 ONLY!!")

        input("\nPress Enter to continue...")

#conditionals program

def conditionals_program():
    while True:
        os.system("cls")
        conditionals_menu()
        option = input("Enter your selected option (1-6): ")
        os.system("cls")

        if option == "1":
            print("\n══════════════════════════════════════════")
            print("\n      |||What are Conditionals?|||")
            print("\n══════════════════════════════════════════")
            print("\nConditionals let your program make decisions.")
            print("A block of code only runs when its condition is True.")
            print("\nPython has three keywords for this: if, elif, else.")
            print("\nExample:")
            print("\nage = 20")
            print("if age >= 18:")
            print('    print("You are an adult")')
            print("\nOutput:")
            print("You are an adult")
            print("\n══════════════════════════════════════════")

        elif option == "2":
            print("\n══════════════════════════════════════════")
            print("\n         |||The if Statement|||")
            print("\n══════════════════════════════════════════")
            print("\nif condition:")
            print("    code that runs when the condition is True")
            print("\nRemember the colon (:) and the indentation.")
            print("\n══════════════════════════════════════════")
            print("\nHere's an interactive example:")
            age = int(input("\nEnter your age--> "))
            if age >= 18:
                print("You are an adult")
            print("(If nothing showed above, the condition was False.)")
            print("\n══════════════════════════════════════════")

        elif option == "3":
            print("\n══════════════════════════════════════════")
            print("\n     |||Basic If-Else Statement|||")
            print("\n══════════════════════════════════════════")
            print("\nelse runs when the if condition is False.")
            print("\nExample:")
            print("\nif age >= 18:")
            print('    print("Adult")')
            print("else:")
            print('    print("Minor")')
            print("\n══════════════════════════════════════════")
            print("\nHere's an interactive example:")
            age = int(input("\nEnter your age--> "))
            if age >= 18:
                print("Adult")
            else:
                print("Minor")

            input("\nPress Enter to continue...")

            print("\n══════════════════════════════════════════")
            print("\nYou can also create a username and \npassword type of program using if-else statement.")
            print("Here's how:")
            print('\nusername = "oopsoops"')
            print('password = "ayoko_na"')
            print('u = input("Input USERNAME ---> ")')
            print('p = input("Input PASSWORD ---> ")')

            print("\nif u == username or p == password :")
            print('        print("username and password correct")')

            print("\nelse:")
            print('        print("access denied")')
            print("\n══════════════════════════════════════════")
            print("\nLet's try using the inputs above to test it.")

            username = "oopsoops"
            password = "ayoko_na"

            u = input("Input USERNAME ---> ")
            p = input("Input PASSWORD ---> ")

            if u == username or p == password :
                print("username and password correct")

            else:
                print("access denied")

            print("\n══════════════════════════════════════════")

        elif option == "4":
            print("\n══════════════════════════════════════════")
            print("\n          |||Elif Statement|||")
            print("\n══════════════════════════════════════════")
            print('\nelif (short for "else if") lets you check several conditions in order. \nPython tests them top to bottom and runs only the first block that is True.')
            print("# elif: only ONE block runs")
            print("\nx = 67")
            print("\nif x > 6:")
            print('     print("greater than 6")')
            print("\nelif x > 7:")
            print('     print("greater than 7")')

            input("\nPress Enter to continue...")

            print("\n══════════════════════════════════════════")
            print("\nHow to make all the elif runs if we include multiple elif?")
            print("Here's how:")
            print('\nage = int(input("Please input your age --->"))')

            print("\nif age >= 0 and age <= 5 :")
            print('    print("That age is considered as INFANT")')

            print("\nelif age >= 6 and age <= 12 :")
            print('    print("That age is considered as a KID")')

            print("\nelif age >= 13 and age <= 15 :")
            print('    print("That age is considered as a PRE TEEN")')

            print("\nelif age >= 16 and age <= 19 :")
            print('    print("That age is considered as a TEENAGER")')

            print("\nelif age >= 20 and age <= 21 :")
            print('    print("That age is considered as a EARLY ADULTHOOD")')

            print("\nelif age >= 22 and age <= 25 :")
            print('    print("AGE INVALID")')

            input("\nPress Enter to continue...")

            print("\n══════════════════════════════════════════")
            print("\nHere's an interactive example:")

            while True:
                age = int(input("Please input your age --->"))

                if age >= 0 and age <= 5 :
                    print("That age is considered as INFANT")

                elif age >= 6 and age <= 12 :
                    print("That age is considered as a KID")

                elif age >= 13 and age <= 15 :
                    print("That age is considered as a PRE TEEN")

                elif age >= 16 and age <= 19 :
                    print("That age is considered as a TEENAGER")

                elif age >= 20 and age <= 21 :
                    print("That age is considered as a EARLY ADULTHOOD")

                elif age >= 22 and age <= 25 :
                    print("AGE INVALID")

                again = input("\nDo you want to try another age? (y/n) ---> ").lower()

                if again == "n":
                    break    # leaves the age loop

            print("\n══════════════════════════════════════════")
        
        elif option == "5":
            print("\n══════════════════════════════════════════")
            print("\n   |||If - Elif - Else Statement|||")
            print("\n══════════════════════════════════════════")
            print("\nelif lets you check more than two possibilities.")
            print("Python checks top to bottom and runs only the FIRST True block.")
            print("\nExample:")
            print("\nif score >= 90:")
            print('    print("A")')
            print("elif score >= 80:")
            print('    print("B")')
            print("elif score >= 70:")
            print('    print("C")')
            print("else:")
            print('    print("F")')
            print("\n══════════════════════════════════════════")
            print("\nAnother example of if-elif-else using the code_challenge3.")
            print("\n#Global Freight Calculator")
            print("#inputs")
            print('\nsender = input("Please Input Your Name:")')
            print('type_of_item = input("Type Item Name:")')
            print('isFragile = input("Is the item Fragile? (T/F) : ")')
            print('isRush = input("Is the item Rush? (T/F) : ")')
            print('weight = float(input("Enter Weight in kg : "))')
            print('distance = float(input("Enter Distance in km : "))')
            print('is_express = input("Is the shipment via Express? (T/F) : ")')
            print('is_international = input("Is the shipment via International? (T/F) : ")')
            print("\n#Base Cost")
            print("\nbase_cost = (weight * 2.50) + (distance * 0.15)	")
            print("\n#Pricing Tiers")
            print("\nif not is_express or not is_international : ")
            print("    total = 0.00")
            print("\nelif is_express and is_international :")
            print("    total = (base_cost * 1.40 ) + 50")
            print("\nelif is_express or (is_international and weight > 20 ) : ")
            print("    total = (base_cost * 1.20) + 25")
            print("\nelif weight > 30 or distance > 1000 :")
            print("    total = base_cost + 30")
            print("\nelse :")
            print("    total = base_cost")
            print('\nprint("========== SHIPPING COST ==========")')
            print('print("Sender:", sender)')
            print('print("TOTAL COST: $", total)')

            print("\n══════════════════════════════════════════")

        elif option == "6":
            break

        else:
            print("You can choose from 1-6 ONLY!!")

        input("\nPress Enter to continue...")

#loops program
def loops_program():
    while True:
        os.system("cls")
        loops_menu()
        option = input("Enter your selected option (1-5): ")
        os.system("cls")

        if option == "1":
            print("\n══════════════════════════════════════════")
            print("\n             |||For Loop|||")
            print("\n══════════════════════════════════════════")
            print("A for loop repeats a block of code once for each item in a sequence, \nsuch as a list, a string, a range of numbers, or a dictionary.")
            print("\nExample:")
            print("\nfor x in range(1000000000000000000):")
            print('    print(x, "- Hello World")')
            print("\nfor y in range(1000000000000000000, 0, -1):")
            print('    print(y)')
            print("\nRunning the outputs here of the example will be very very very loooooong \nso we will create another sane example.")
            print("\nfor i in range(1, 6):")
            print("     print(i)")
            print("\nOutput:")
            for i in range(1, 6):
                print(i)

            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")

            print("\n══════════════════════════════════════════")
            print("\nAnother example of for loop using the activity15:")
            print("\nfor x in range(1, 6, 1):")
            print("    for y in range(1, 67, 1):")
            print('    print(y, end= " ")')
            print("print()")
            print("\nOutput:")
            for x in range(1, 6, 1):
                 for y in range(1, 67, 1):
                    print(y, end= " ")
            print()

            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")

            print("\n══════════════════════════════════════════")
            print("\nHow about we use the loop to create a half triangle? Here's how:")
            print("\nfor x in range(1, 20):")
            print("    for y in range(1, x + 1):")
            print('        print("*", end=" ")')
            print("    print()")
            print("\nOutput:")
            for x in range(1, 20):
                for y in range(1, x + 1):
                    print("*", end=" ")
                print()

            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")

            print("\n══════════════════════════════════════════")
            print("\nAnother example of half triangle using loop:")

            print("for x in range(8, 1, -1):")
            print("    for y in range(1, x):")
            print('        print("*", end=" ")')
            print("    print()")
            
            print("print()")
            
            print('print("==========================")')
            
            print("print()")
            
            print("for j in range(1, 8):")
            print("    for g in range(1, j+1):")
            print('        print(j, end=" ")')
            print("    print()")
            print("\nOutput:")
            for x in range(8, 1, -1):
                for y in range(1, x):
                    print("*", end=" ")
                print()

            print()

            print("==========================")

            print()

            for j in range(1, 8):
                for g in range(1, j+1):
                    print(j, end=" ")
                print()

            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")
            
            print("\n══════════════════════════════════════════")
            print("\nUsing for loop to create X shape:")
            print("\nfor x in range(5):")
            print("    for y in range(5):")
            print("        if x + y == 4 or x==y:")
            print('            print("*", end="")')
            print("        else:")
            print('            print(" ", end="")')
            print("    print()")
            print("\nOutput:")
            for x in range(5):
                for y in range(5):
                    if x + y == 4 or x==y:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")
                        
            print("\n══════════════════════════════════════════")
            print("\nHere's another sets of example using for loop:")
            print("\nEx.1")
            print("\nnum = 1")
            print("for x in range (5):")
            print("    for y in range (x + 1):")
            print('        print(num, end=")')
            print("        num = num + 1")
            print("    print()")
            print("\nOutput:")
            num = 1
            for x in range (5):
                for y in range (x + 1):
                    print(num, end=" ")
                    num = num + 1
                print()

            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")
                                    
            print("\n══════════════════════════════════════════")
            print("\nEx.2") #diamond
            print("\nn=4")
            print("for i in range(0,n):")
            print("    for j in range(0,n-i-1):")
            print('        print(end=" ")')
            print("    for j in range(0,i+1):")
            print('        print("* ",end="")')
            print("    print()")
            print("\nfor x in range(n-1,0,-1):")
            print("    for y in range(n,x,-1):")
            print('        print(end=" ")')
            print("    for y in range (0,x):")
            print('        print("* ",end="")')
            print("    print()")
            print("\nOutput:")
            n=4
            for i in range(0,n):
                for j in range(0,n-i-1):
                    print(end=" ")
                for j in range(0,i+1):
                    print("* ",end="")
                print()

            for x in range(n-1,0,-1):
                for y in range(n,x,-1):
                    print(end=" ")
                for y in range (0,x):
                    print("* ",end="")
                print()

            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")
                                    
            print("\n══════════════════════════════════════════")
            print("\nEx.3")
            print("\nfor x in range (7):")
            print("    for y in range (1,14):")
            print("        if x + y == 7 or y - x == 7 or x == 6:")
            print('            print("*",end="")')
            print("        else:")
            print('            print(" ",end="")')
            print("    print()")
            print("\nfor x in range (5):")
            print("    for y in range (5):")
            print("        if x + y == 4 or x == 0 or x == 4:")
            print('            print("*",end="")')
            print("        else:")
            print('            print(" ",end="")')
            print("    print()")
            print("\nOutput:")
            for x in range (7):
                for y in range (1,14):
                    if x + y == 7 or y - x == 7 or x == 6:
                        print('*',end='')
                    else:
                        print(' ',end='')
                print()
            print()
            print("===============================")
            print()
            for x in range (5):
                for y in range (5):
                    if x + y == 4 or x == 0 or x == 4:
                        print('*',end='')
                    else:
                        print(' ',end='')
                print()

            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")
                                                
            print("\n══════════════════════════════════════════")
            print("\nEx.4") #parallelogram
            print("\nn=7")
            print("r=4")

            print("\nfor y in range(n):")
            print("    for x in range(r):")
            print("        if x+y==r-1 or (x==0 and y>=3):")
            print('            print("*", end=" ")')
            print("        elif (x==r-1 and y<=3) or (x+y==n-1 and y>=4):")
            print('            print("*", end=" ")')
            print("        else:")
            print('            print(" ", end=" ")')
            print("    print()")
            print("\nOutput:")
            n=7
            r=4

            for y in range(n):
                for x in range(r):
                    if x+y==r-1 or (x==0 and y>=3):
                        print('*', end=' ')
                    elif (x==r-1 and y<=3) or (x+y==n-1 and y>=4):
                        print('*', end=' ')
                    else:
                        print(' ', end=' ')
                print()

            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")
                                                            
            print("\n══════════════════════════════════════════")
            print("\nEx.5") #box
            print("\nfor x in range (5):")
            print("    for y in range (5):")
            print("        if x == 0 or x == 4 or y == 0 or y == 4:")
            print('            print("* ", end="")')
            print("        else:")
            print('            print(" ", end=" ")')
            print("    print()")
            print('\nsize=int(input("Enter the size of the box: "))')
            print("\nfor x in range (size):")
            print("    for y in range (size):")
            print("        if x == 0 or x == size-1 or y == 0 or y == size-1:")
            print('            print("* ", end="")')
            print("        else:")
            print('            print(" ", end=" ")')
            print("    print()")
            print("══════════════════════════════════════════")
            print("\nfor x in range (7):")
            print("    for y in range (14):")
            print("        if x==0 or x==6:")
            print('            print("*", end="")')
            print("        elif y==13 or y==0:")
            print('            print("*", end="")")')
            print("        else:")
            print('            print(" ", end="")')
            print("    print()")
            print('\nrow=int(input("Enter number of rows: "))')
            print('column=int(input("Enter number of columns: "))')
            print("\nfor x in range (row):")
            print("    for y in range (column):")
            print("        if x==0 or x==row-1:")
            print('            print("*", end="")')
            print("        elif y==0 or y==column-1:")
            print('            print("*", end="")')
            print("        else:")
            print('            print(" ", end="")')
            print("    print()")
            print("══════════════════════════════════════════")
            print("\nOutput1:")
            for x in range (5):
                for y in range (5):
                    if x == 0 or x == 4 or y == 0 or y == 4:
                        print("* ", end="")
                    else:
                        print(" ", end=" ")
                print()
            print("\n══════════════════════════════════════════")
            print("\nOutput2:")
            for x in range (7):
                for y in range (14):
                    if x==0 or x==6:
                        print("*", end="")
                    elif y==13 or y==0:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()
                
            print("\n══════════════════════════════════════════")
        
        elif option == "2":
            print("\n══════════════════════════════════════════")
            print("\n          |||While Loop|||")
            print("\n══════════════════════════════════════════")
            print("\nA while loop repeats a block of code as long as its condition is True. \nWhen the condition becomes False, the loop stops.")
            print("\nExample:")
            print("\ncount = 1")
            print("while count <= 5:")
            print('    print("watashi wa star")')
            print("    count = count + 1")
            print("\nOutput:\nwatashi wa star\nwatashi wa star\nwatashi wa star\nwatashi wa star\nwatashi wa star")

            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")

            print("\n══════════════════════════════════════════")
            print("\nAnother example of while loop in making a username and password program (activity19):")
            print("\nfrom getpass import getpass")
            print("islogin=False")
            print("loginAttempts=0")
            print('\nusername="admin"')
            print('password="dikonakaya"')
            print("\nwhile islogin == False:")
            print('    uname = input("Enter your username ---> ")')
            print('    pword = getpass("Enter your password ---> ")')
            print("\n    if uname == username and pword == password:")
            print('        print("Login successful!")')
            print('        print("Total Login Attempts: ", loginAttempts)')
            print("        islogin = True")
            print("    else:")
            print('        print("Login failed! Please try again.")')
            print("        loginAttempts += 1")
            print("        islogin = False")
            print("\nWhat does getpass do in your program? \nWhat it does: getpass() works like input(), but it hides what the user types. \nThat makes it useful for passwords.")
            print("\n══════════════════════════════════════════")

        elif option == "3":
            print("\n══════════════════════════════════════════")
            print("\n         |||Break Statement|||")
            print("\n══════════════════════════════════════════")
            print("A break statement exits the loop immediately, \neven if the loop condition is still true.")
            print("\nExample:")
            print("\ncount = 1")
            print("\nwhile count <= 10:")
            print("    if count == 4:")
            print("        break")
            print("    print(count)")
            print("    count += 1")
            print('\nprint("Loop ended")')
            print("\nOutput: \n1\n2\n3\nLoop Ended")
            print("\n══════════════════════════════════════════")


            input("\nPress Enter to continue...")

            print("\n══════════════════════════════════════════")
            print("\nHere's an  example using boolean variable \nin while loop with break and using the activity18")
            print("\nflood_control = True")
            print("\nwhile flood_control == True:")
            print('    ask = input("Do you want to continue? (yes/no) ----> ")')
            print('    if ask.lower() == "yes":')
            print('        print("Continuing the program...")')
            print("        continue")
            print("    else:")
            print('        print("Exiting the program...")')
            print("        break")
            print("\n══════════════════════════════════════════")

        elif option == "4":
            print("\n══════════════════════════════════════════")
            print("\n       |||Continue Statement|||")
            print("\n══════════════════════════════════════════")
            print("A continue statement skips the rest of the current pass through the loop \nand jumps back to the condition check. Unlike break, the loop itself keeps going.")
            print("\nExample:")
            print("\ncount = 0")
            print("\nwhile count < 5:")
            print("    count += 1")
            print("    if count == 3:")
            print("        continue")
            print("    print(count)")
            print("\nOutput: \n1\n2\n3\n4\n5")
            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")

            print("\n══════════════════════════════════════════")
            print("\nThis is another example of using continue in while loop:")
            print("\nanime = []")
            print("\nisContinue = True")
            print("\nwhile isContinue == True:")
            print('    ans=input("Do you know any anime?? (yes/no)").lower()')
            print('\n    if ans == "yes":')
            print('        title=input("What is the title of the anime --->")')
            print("        anime.append(title)")
            print('        ans=input("Do you wish to continue (yes/no)").lower()')
            print('        if ans == "yes":')
            print('            print("Continue")')
            print("            continue")
            print("    else:")
            print("        print(anime)")
            print("\nAs you choose to continue the code will run unless you choose to type no, \nthe program will print all of the anime you typed.")
            print("\n══════════════════════════════════════════")


        elif option == "5":
            break

        else:
            print("You can choose from 1-5 ONLY!!")

        input("\nPress Enter to continue...")

#lists program

def lists_program():
    while True:
        os.system("cls")
        lists_menu()
        option = input("Enter your selected option (1-4): ")
        os.system("cls")

        if option == "1":
            print("\n══════════════════════════════════════════")
            print("\n          |||Creating Lists|||")
            print("\n══════════════════════════════════════════")
            print("A list is an ordered collection of items stored in one variable. \nLists are written with square brackets [], with items separated by commas.")
            print("\nExample:")
            print('\ncolor = ["red", "yellow", "blue"]')
            print("print(fruits)")
            print("\nOutput:\n\n['red', 'yellow', 'blue']")
            print("\n══════════════════════════════════════════")
            print("\nAnother example:")
            print("\nVenti=['Mondstadt',  'Anemo',  'Bow']")
            print("\nprint(Venti)")
            print("\nOutput: \n['Mondstadt',  'Anemo',  'Bow']")
            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")
            
            print("\n══════════════════════════════════════════")
            print("\nActivity 17 as the example:")
            print('\nfruits=["Lipute", "Longgan", "Duhat", "Atis"]')
            print("print(fruits)")
            print("\nOutput:\n\n['Lipute', 'Longgan', 'Duhat', 'Atis']")
            print("\n══════════════════════════════════════════")

        elif option == "2":
            print("\n══════════════════════════════════════════")
            print("\n       |||Accessing Lists|||")
            print("\n══════════════════════════════════════════")
            print("Accessing a list means getting items out of it. You can do this by \nposition (index), with a loop, or by searching for a value.")
            print("\nPositions start at 0, not 1.")
            print("\nExample:")
            print('\nfruits = ["apple", "banana", "mango"]')
            print("print(fruits[1])")
            print("print(fruits[0])")
            print("print(fruits[0])")
            print("\nOutput:\n\n['banana', 'apple', 'apple']")
            print("\n══════════════════════════════════════════")
            print("\nAnother example:")
            print("\nVenti=['Mondstadt',  'Anemo',  'Bow']")
            print("\nprint(Venti[0])")
            print("print(Venti[1])")
            print("print(Venti[-1])")
            print("\nOutput: \nMondstadt \nAnemo \nBow")
            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")

            print("\n══════════════════════════════════════════")
            print("\nActivity 17 as the example:")
            print('\nfruits=["Lipute", "Longgan", "Duhat", "Atis"]')
            print("\nprint(fruits[3])")
            print("print(fruits[0])")
            print("print(fruits[2])")
            print("\nOutput:")
            print("Atis")
            print("Lipute")
            print("Duhat")
            print("\n══════════════════════════════════════════")


        elif option == "3":
            print("\n══════════════════════════════════════════")
            print("\n       |||Modifying Lists|||")
            print("\n══════════════════════════════════════════")
            print("Modifying a list means changing, adding, or removing items after the list is created. \nLists are mutable, so they can be changed in place.")
            print("\nExample:")
            print('fruits = ["apple", "banana", "mango"]')
            print('\nfruits[1] = "strawberry"')
            print("print(fruits)")
            print("\nOutput:\n\n['apple', 'strawberry', 'mango']")
            print("\n══════════════════════════════════════════")
            print("\nAnother example:")
            print("\nVenti=['Mondstadt',  'Anemo',  'Bow']")
            print('\nVenti.insert(1, "A Bard")')
            print("print(Venti)")
            print("\nOutput: \n['Mondstadt',  'A Bard',  'Bow']")
            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")
            
            print("\n══════════════════════════════════════════")
            print("\nActivity 17 as the example:")
            print('\nfruits=["Lipute", "Longgan", "Duhat", "Atis"]')
            print('fruits.insert(1, "Lansones")')
            print("print(fruits)")
            print("\nOutput: \n['Lipute', 'Lansones', 'Longgan', 'Duhat', 'Atis']")
            print("\n══════════════════════════════════════════")
            print("\nYou can also add an item in the list using append.")
            print("\nappend() adds one item to the end of a list. It changes the list itself.")
            print("It adds only one item at a time:")
            print('\nfruits.append("Kaimito")')
            print('fruits.append("Pakwan")')
            print('fruits.append("Mangga")')
            print('fruits.append("Rambutan")')
            print('fruits.append("Passion Fruit")')
            print("print(fruits)")
            print("\nOutput: \n['Lipute', 'Longgan', 'Duhat', 'Atis', 'Pinya', 'Kaimito', 'Pakwan', 'Mangga', 'Rambutan', 'Passion Fruit']")
            print("\n══════════════════════════════════════════")

        elif option == "4":
            print("\n══════════════════════════════════════════")
            print("\n          |||Slicing Lists|||")
            print("\n══════════════════════════════════════════")
            print("Slicing takes a part of a list and gives you a new list. \nThe original list stays unchanged.")
            print("\nExample:")
            print("numbers = [10, 20, 30, 40, 50]")
            print("print(numbers[1:4])")
            print("print(numbers[:2])")
            print("print(numbers[2:])")
            print("\nOutput: \n[20, 30, 40] \n[10, 20] \n[30, 40, 50]")
            print("\n══════════════════════════════════════════")
            print("\nAnother example:")
            print("\nVenti=['Mondstadt', 'A Bard',  'Anemo',  'Bow']")
            print("\nprint(Venti[2:4])")
            print("\nOutput: \n['Anemo',  'Bow']")
            print("\n══════════════════════════════════════════")

            input("\nPress Enter to continue...")
            
            print("\n══════════════════════════════════════════")

            print("\nActivity 17 as the example:")
            print('\nfruits=["Lipute", "Longgan", "Duhat", "Atis", "Pinya", "Kaimito", "Pakwan", "Mangga", "Rambutan", "Passion Fruit"]')
            print("print(fruits[0:3])")
            print("print(fruits[-5:-1])") 
            print("print(fruits[-5:])")
            print("print(fruits[:-2])")
            print("\nOutput:")
            print("['Lipute', 'Lansones', 'Longgan']")
            print("['Kaimito', 'Pakwan', 'Mangga', 'Rambutan']")
            print("['Kaimito', 'Pakwan', 'Mangga', 'Rambutan', 'Passion Fruit']")
            print("['Lipute', 'Lansones', 'Longgan', 'Duhat', 'Atis', 'Pinya', 'Kaimito', 'Pakwan', 'Mangga']")
            print("\n══════════════════════════════════════════")

        elif option == "5":
            print("\n══════════════════════════════════════════")
            print("\n         |||Dictionary List|||")
            print("\n══════════════════════════════════════════")

            #CHARACTER DICTIONARIES WITH DESCRIPTION, ELEMENT, AND WEAPON
            #Mondstadt
            Venti=['He is a free-spirited, wine-loving bard of Mondstadt, belying his identity as Barbatos, the Anemo Archon', 'Anemo', 'Bow']
            Kaeya=['Cavalry Captain of the Knights of Favonius', 'Cryo', 'Sword']
            Diluc=['The Darknight Hero', 'Pyro', 'Claymore']
            Lohen=['Vice Captain of the Knights of Favonius', 'Cryo', 'Sword']
            Bennett=['Sole active member of Benny''s Adventure Team due to his extreme bad luck', 'Pyro', 'Sword']
            Durin=['A dragon created by the Hexenzirkel witch Andersdotter in the storybook world of Simulanka,  initially likened after the original Durin in an attempt to write a new ending for the originals tale', 'Pyro', 'Sword']
            Varka=['The Grand Master of the Knights of Favonius and the current Knight of Boreas', 'Anemo', 'Claymore']
            #Liyue
            Zhongli=['A consultant of the Wangsheng Funeral Parlor, he is later revealed to be the Geo Archon.', 'Geo', 'Polearm']
            Xiao=['He is an adeptus, under the name Alatus, and the sole surviving member of the five foremost Yakshas dispatched by Morax to subdue the demonic spirits that plagued Liyue', 'Anemo', 'Polearm']
            Xingqiu=['He is the second son of the Guild Manager of the Feiyun Commerce Guild, an influential group in Liyue, and is also a self-proclaimed practitioner of the Guhua Clans arts', 'Hydro', 'Sword']
            Chongyun=['Born with an excess of yang (positive) energy, Chongyun has become a highly effective exorcist in Liyue — so effective to the point where he has not seen a spirit himself, as they immediately flee when he approaches', 'Cryo', 'Claymore']
            Yanfei=['One of the few half-illuminated-beasts who have not signed a contract with Rex Lapis, Yanfei nevertheless works for the betterment of Liyue as a premier legal advisor who values fairness', 'Pyro', 'Catalyst']
            Baizhu=['The owner of Bubu Pharmacy and Qiqi s guardian, Dr. Baizhu is a master of the medicinal arts and the latest recipient of a generational contract with a white snake named Changsheng', 'Dendro', 'Catalyst']
            #Inazuma
            Raiden_Shogun=['The Raiden Shogun consists of two distinct beings sharing a single body: Ei, the current Electro Archon of Inazuma, and the Shogun, the puppet created by Ei to govern Inazuma and rule in her stead', 'Electro', 'Polearm']
            Kaedehara_Kazuha=['A wandering samurai of the once-famed Kaedehara Clan with an ability to read the sounds of nature, Kazuha is a temporary crewmember of The Crux', 'Anemo', 'Sword']
            Arataki_Itto=['A loud and proud descendant of the crimson oni, Itto is also the leader and founder of the Arataki Gang. While not a villain, his reputation as a delinquent in Inazuma City leaves something to be desired', 'Geo', 'Claymore']
            Kamisato_Ayato=['He is the current head of the Kamisato Clan, the older brother of Kamisato Ayaka, and the Yashiro Commissioner', 'Hydro', 'Sword']
            #Sumeru
            Nahida=['As Lesser Lord Kusanali and the Dendro Archon, she strives to have a stronger presence in Sumeru now that she has been freed from her extensive confinement in the Sanctuary of Surasthana', 'Dendro', 'Catalyst']
            Tighnari=['Tighnari is the stern Chief Officer of the Forest Rangers and Collei s mentor. Despite his intelligence, he prefers to live a solitary life in the depths of Avidya Forest rather than in the ivory tower of Sumeru Akademiya', 'Dendro', 'Bow']
            Cyno=['As the General Mahamatra, Cyno leads the Matra and strikes fear into the hearts of researchers of the Sumeru Akademiya. In spite of this, Cyno has a fun side outside of his role in the Akademiya, as he has an affinity for Genius Invokation TCG and constantly cracks unfunny jokes', 'Electro', 'Polearm']
            Kaveh=['The architect behind the Palace of Alcazarzaray, Kaveh was a student of the Kshahrewar Darshan of the Sumeru Akademiya and graduated with honors, earning the moniker Light of Kshahrewar', 'Dendro', 'Claymore']
            Alhaitham=['Alhaitham is a member of the Haravatat of the Sumeru Akademiya and the Akademiya s Scribe, responsible for documenting their findings and drafting ordinances', 'Dendro', 'Sword']
            Wanderer=['He was once Scaramouche, the Sixth of the Eleven Fatui Harbingers, also known by his codename "The Balladeer." After erasing his previous identities from Irminsul, he became a drifter until he willingly regained his memories. He is currently a Driyosh of the Vahumana Darshan', 'Anemo', 'Catalyst']
            #Fontaine
            Furina=['Introduced as the flamboyant and overconfident Hydro Archon, Furinas theatrics are eventually revealed to be a carefully maintained public persona, which she later abandons in favor of living a humbler life as an actress and artistic consultant.', 'Hydro', 'Sword']
            Neuvillette=['Neuvillette is the Iudex of Fontaine, and the leader of the Marechaussee Phantom. While Neuvillette upholds the rules of the court with utmost reverence, he is quite aloof when dealing with human emotions and often distances himself from the public eye.', 'Hydro', 'Catalyst']
            Wriothesley=['Having killed his abusive foster parents to save his adoptive siblings, Wriothesley was sentenced and exiled to the Fortress of Meropide in his teenage years. He eventually became its Administrator and has enforced a series of reforms under his rule, serving as a role model for the prisoners.', 'Cryo', 'Catalyst']
            Navia=['She is the optimistic president of the Spina di Rosula, a mantle previously held by her late father Callas. Her enthusiastic and tenacious spirit allow her to push on with helping the people of Fontaine in spite of the various losses in her life.', 'Geo', 'Claymore']
            #Natlan
            Chasca=['The most infamous Peacemaker of the Flower-Feather Clan and no stranger to the Night Warden Wars, Chasca bears the Ancient Name of VK ("VK," Vuka)', 'Anemo', 'Bow']
            Ororon=['Born with an "incomplete" soul, Ororon is an oddball from the Masters of the Night-Wind who bears the Ancient Name BDI ("BDI," Bidii). He lives a humble life outside of the tribal grounds, tending to his vegetables and Phlogiston Aphids', 'Electro', 'Bow']
            #Snezhnaya
            Tsaritsa=['As the Tsaritsa and Cryo Archon, Anastasya rules Snezhnaya as a cold but benevolent figure, having declared war against the Heavenly Principles for the transgressions they committed against the people of Teyvat', 'Cryo', 'Bow']
            Arlecchino=['She is the Fourth of the Eleven Fatui Harbingers and the current head of the House of the Hearth. She is addressed as "Father" by members of the House, who she calls her "children."', 'Pyro', 'Polearm']
            Columbina=['Known as the Moon Goddess of Nod-Krai, Kuutar to the Frostmoon Scions, and formerly The Damselette, Third of the Fatui Harbingers, she was born into an unkind world and cast into solitude from the moment of her creation. Though she bears many names, to those closest to her she is Columbina Hyposelenia—and she prefers it that way.', 'Hydro', 'Catalyst']
            Flins=['A Lightkeeper of Nod-Krai, lone guardian of the lighthouse and graveyard on the Final Night Cemetery. Though appearing enigmatic and cold, he is a cultured and courtly gentleman, and one of the last of the Snowland Fae still in Nod-Krai.', 'Electro', 'Polearm']

            #MAIN DICTIONARY OF CHARACTERS NAMES

            Mondstadt={'Venti': Venti, 'Kaeya': Kaeya, 'Diluc': Diluc, 'Lohen': Lohen, 'Bennett': Bennett, 'Durin': Durin, 'Varka': Varka}
            Liyue={'Zhongli': Zhongli, 'Xiao': Xiao, 'Xingqiu': Xingqiu, 'Chongyun': Chongyun, 'Yanfei': Yanfei, 'Baizhu': Baizhu}
            Inazuma={'Raiden Shogun': Raiden_Shogun, 'Kaedehara Kazuha': Kaedehara_Kazuha, 'Arataki Itto': Arataki_Itto, 'Kamisato Ayato': Kamisato_Ayato}
            Sumeru={'Nahida': Nahida, 'Tighnari': Tighnari, 'Cyno': Cyno, 'Kaveh': Kaveh, 'Alhaitham': Alhaitham, 'Wanderer': Wanderer}
            Fontaine={'Furina': Furina, 'Neuvillette': Neuvillette, 'Wriothesley': Wriothesley, 'Navia': Navia}
            Natlan={'Chasca': Chasca, 'Ororon': Ororon}
            Snezhnaya={'Tsaritsa': Tsaritsa, 'Arlecchino': Arlecchino, 'Columbina': Columbina, 'Flins': Flins}

            #CATEGORY OF NATIONS
            Teyvat={'Mondstadt': Mondstadt, 'Liyue': Liyue, 'Inazuma': Inazuma, 'Sumeru': Sumeru, 'Fontaine': Fontaine, 'Natlan': Natlan, 'Snezhnaya': Snezhnaya}

            #THE MAIN DICTIONARY
            game = {"Genshin Impact": Teyvat}

            teyvat = game["Genshin Impact"]    # the nations: Mondstadt, Liyue, ...

            while True:
                print("\n=== TEYVAT DICTIONARY ===")
                print("1. See the characters of a nation")
                print("2. Search a character by name")
                print("3. Search characters by element")
                print("4. Exit")
                option = input("Choose (1-4): ")

                if option == "1":
                    print("\nNations:")
                    for nation in teyvat:
                        print("-", nation)

                    choice = input("\nType a nation: ").strip().title()

                    if choice in teyvat:
                        print(f"\nCharacters of {choice}:")
                        for name in teyvat[choice]:
                            print("-", name)

                        pick = input("\nType a character name to see details: ").strip().lower()
                        for name in teyvat[choice]:
                            if pick == name.lower():
                                info = teyvat[choice][name]
                                print("\nName:   ", name)
                                print("Element:", info[1])
                                print("Weapon: ", info[2])
                                print("About:  ", info[0])
                    else:
                        print("That nation was not found.")

                elif option == "2":
                    keyword = input("\nType a name (or part of it): ").strip().lower()
                    found = False

                    for nation in teyvat:
                        for name in teyvat[nation]:
                            if keyword in name.lower():
                                info = teyvat[nation][name]
                                print("\nName:   ", name, f"({nation})")
                                print("Element:", info[1])
                                print("Weapon: ", info[2])
                                print("About:  ", info[0])
                                found = True

                    if not found:
                        print("No character found.")

                elif option == "3":
                    element = input("\nType an element (Pyro, Hydro, Cryo...): ").strip().lower()
                    found = False

                    for nation in teyvat:
                        for name in teyvat[nation]:
                            info = teyvat[nation][name]
                            if info[1].lower() == element:
                                print("-", name, f"({nation})")
                                found = True

                    if not found:
                        print("No character with that element.")

                elif option == "4":
                    print("Goodbye!")
                    break

                else:
                    print("Invalid choice, please type 1-4.")

            else:
                print("Invalid choice, please type 1-7.")

        elif option == "6":
            break

        else:
            print("You can choose from 1-5 ONLY!!")

        input("\nPress Enter to continue...")

#functions program

def functions_program():
    while True:
        os.system("cls")
        functions_menu()
        option = input("Enter your selected option (1-4): ")
        os.system("cls")

        if option == "1":
            print("\n══════════════════════════════════════════")
            print("\n       |||Defining Functions|||")
            print("\n══════════════════════════════════════════")
            print("\nA function is a named block of code that you write once \nand run whenever you need it.")
            print("\nYou create it with def and run it by calling its name with ().")
            print("\nExample:")
            print("\ndef greet():")
            print('    print("Hello! I am You")')
            print('    print("Welcome to Python Fundamentals")')
            print("\ngreet()")
            print("greet()")
            print("\nOutput:")
            print("Hello! I am You")
            print("Welcome to Python Fundamentals")
            print("Hello! I am You")
            print("Welcome to Python Fundamentals")
            print("\n══════════════════════════════════════════")
        
            input("\nPress Enter to continue...")
                
            print("\n══════════════════════════════════════════")
            print("\nHere's an interactive example:")
            times = int(input("\nHow many times should a greet() run?--> "))
                
            def greet():
                print("Hello! I am You")
                print("Welcome to Python Fundamentals")
                
            for i in range(times):
                greet()
                
            print("\nRemember: defining a function does nothing until you call it.")
            print("\n══════════════════════════════════════════")

        elif option == "2":
            print("\n══════════════════════════════════════════")
            print("\n     |||Parameters and Arguments|||")
            print("\n══════════════════════════════════════════")
            print("\nA parameter is a variable inside the parentheses of def.")
            print("An argument is the actual value you pass when calling it.")
            print("\nExample:")
            print("\ndef greet(name):")
            print('    print(f"Hello, {name}!")')
            print('\ngreet("Maria")')
            print('greet("Ella")')
            print("\nOutput:")
            print("Hello, Maria!")
            print("Hello, Ella!")
            print("\n══════════════════════════════════════════")
            
            input("\nPress Enter to continue...")
            
            print("\n══════════════════════════════════════════")
            print("\nA function can have many parameters:")
            print("\ndef add(a, b):")
            print("    print(a + b)")
            print("\n══════════════════════════════════════════")
            print("\nHere's an interactive example:")
            
            def add(a, b):
                print(f"{a} + {b} = {a + b}")
            
            a = int(input("\nChoose a number--> "))
            b = int(input("Choose a number--> "))
            add(a, b)

            print("\n══════════════════════════════════════════")

        elif option == "3":
            print("\n══════════════════════════════════════════")
            print("\n       |||The return Statement|||")
            print("\n══════════════════════════════════════════")
            print("The return statement sends a value back from a function to the \nplace where it was called, and it ends the function immediately.")
            print("\nExample:")
            print("\ndef add(a, b):")
            print("    return a + b")
            print("\nresult = add(5, 3)")
            print("print(result * 10)")
            print("\nOutput:")
            print("80")
            print("\n══════════════════════════════════════════")
            
            input("\nPress Enter to continue...")
            
            print("\n══════════════════════════════════════════")
            print("\nHere's an interactive example:")
            
            def square(number):
                return number * number
            
            n = int(input("\nChoose a number--> "))
            result = square(n)
            print(f"The square of {n} is {result}")
            print(f"And that result plus 1 is {result + 1}")

            print("\nWe could use the result again because the function returned it.")
            print("\n══════════════════════════════════════════")

        elif option == "4":
            print("\n══════════════════════════════════════════")
            print("\n     |||Functions with if / elif|||")
            print("\n══════════════════════════════════════════")
            print("\nFunctions can use conditionals and return the result.")
            print("\nExample:")
            print("\ndef grade(score):")
            print("    if score >= 90:")
            print('        return "A"')
            print("    elif score >= 80:")
            print('        return "B"')
            print("    elif score >= 70:")
            print('        return "C"')
            print("    else:")
            print('        return "F"')
            print("\n══════════════════════════════════════════")
            
            input("\nPress Enter to continue...")
            
            print("\n══════════════════════════════════════════")
            print("\nHere's an interactive example:")
            
            def grade(score):
                if score >= 90:
                    return "A"
                elif score >= 80:
                    return "B"
                elif score >= 70:
                    return "C"
                else:
                    return "F"
            
            while True:
                score = int(input("\nEnter a score (0-100)--> "))
                print(f"Grade: {grade(score)}")
            
                while True:
                    again = input("\nTry another score? (y/n)--> ").lower()
                    if again == "y" or again == "n":
                        break
                    print("Please type only y or n.")
            
                if again == "n":
                    break

            print("\n══════════════════════════════════════════")

            
        elif option == "5":
            break

        else:
            print("PLEASE CHOOSE FROM 1-5 ONLY!!")

        input("\nPress Enter to continue...")

main_menu()
