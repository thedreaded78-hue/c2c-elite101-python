import random
import Chatbot_Lists as CS

def questions_set_1():
    Name_First = input("What is your first name? ")
    CS.saved_questions["First Name"] = Name_First

    while True:
        Name_Middle_Unknown = input("Do you have a middle name? ").strip().lower()
        if Name_Middle_Unknown in CS.yes_possibilities:
            Name_Middle = input("What is your middle name? ")
            CS.saved_questions["Middle Name"] = Name_Middle
            break
        elif Name_Middle_Unknown in CS.no_possibilities:
            CS.saved_questions["Middle Name"] = "None"
            break
        else:
            print("I didn't quite get that, please try again.")

    Name_Last = input("What is your last name? ")
    CS.saved_questions["Last Name"] = Name_Last

    while True:
        print(CS.Ethnicities)
        Ethnicity = input("What is your ethnicity? ").strip().title()
        if Ethnicity in CS.Ethnicities:
            CS.saved_questions["Ethnicity"] = Ethnicity
            break
        else:
            print("I didn't quite get that, please try again.")

    while True:
        print(CS.Sex)
        ur_Sex = input("What is your sex? ").strip().title()
        if ur_Sex in CS.Sex:
            CS.saved_questions["Gender"] = ur_Sex
            break
        else:
            print("I didn't quite get that, please try again.")

    while True:
        Zip_Code = input("What is your zipcode? ")
        digit_count = sum(c.isdigit() for c in Zip_Code)
        if digit_count == 5 and Zip_Code.isdigit():
            CS.saved_questions["ZipCode"] = Zip_Code
            break
        else:
            print("A zipcode must be 5 digits!")

    while True:
        Apply_Notsure = input("Are you applying for a position in education? ").strip().lower()
        if Apply_Notsure in CS.yes_possibilities:
            while True:
                print(CS.positions_in_education)
                PIE = input("What position in education do you want to apply for? ").strip().title()
                if PIE in CS.positions_in_education:
                    CS.saved_questions["Position Applying for"] = PIE
                    while True:
                        schoolgrade = input("Which type of school would you prefer working in? (Pre-K, Kindergarten, Elementary, Middle, Junior High, Highschool) ").strip().title()
                        if schoolgrade in CS.gradeschool:
                            CS.saved_questions["Type of school you prefer to work in"] = schoolgrade
                            break
                        else:
                            print("I didn't quite get that, please try again.")
                    break
                else:
                    print("I didn't quite get that, please try again.")
            break
        elif Apply_Notsure in CS.no_possibilities:
            print("Ok!")
            break
        else:
            print("I didn't quite understand that, please try again.")

    while True:
        Ask_Child = input("Do you have a child attending or about to attend school? ").strip().lower()
        if Ask_Child in CS.yes_possibilities:
            while True:
                global Grade
                Grade = input("What grade is your child entering or is currently in? ").strip().title()

                if Grade in CS.grades:
                    CS.saved_questions["Grade of Student"] = Grade
                    break
                else:
                    print("I didn't quite get that, please try again.")

            while True:
                Sports = input("Is your child interested in sports? ").strip().lower()
                if Sports in CS.yes_possibilities:
                    CS.saved_questions["Does your child do sports?"] = "Yes"
                    break
                elif Sports in CS.no_possibilities:
                    CS.saved_questions["Does your child do sports?"] = "No"
                    break
                else:
                    print("I didn't quite get that, please try again.")

            while True:
                Academics = input("Is your child very academic? ").strip().lower()
                if Academics in CS.yes_possibilities:
                    CS.saved_questions["Is your child very academic?"] = "Yes"
                    break
                elif Academics in CS.no_possibilities:
                    CS.saved_questions["Is your child very academic?"] = "No"
                    break
                else:
                    print("I didn't quite get that, please try again.")

            while True:
                Arts = input("Does your child do arts (music, art, dance, theatre, etc.)? ").strip().lower()
                if Arts in CS.yes_possibilities:
                    CS.saved_questions["Does your child do arts (music, art, dance, theatre, etc.)"] = "Yes"
                    break
                elif Arts in CS.no_possibilities:
                    CS.saved_questions["Does your child do arts (music, art, dance, theatre, etc.)"] = "No"
                    break
                else:
                    print("I didn't quite get that, please try again.")
            break

        elif Ask_Child in CS.no_possibilities:
            print("Ok!")
            break
        else:
            print("I didn't quite get that, please try again.")

    Income = input("How much is your annual income? ")
    CS.saved_questions["Average Household Income"] = Income

    print("Thank you for answering all the questions!")
