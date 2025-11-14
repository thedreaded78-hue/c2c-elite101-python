import Chatbot_Lists as CS
import Chatbot_questions as CQ

def get_input(key):
    return input(f"Enter the {key} (information) you may want to change: ")

def checking():
    while True:
        key_to_edit = input("Enter information you want to edit (or 'done' if this is all true!): ")
        if key_to_edit == 'done':
            break
        if key_to_edit in CS.saved_questions:
            CS.saved_questions[key_to_edit] = get_input(key_to_edit)
        else:
            print("Key not found.")

    while True:
        ask_if_done = input("Are you sure? ")
        if ask_if_done.lower() in CS.no_possibilities:
            checking()
            break
        elif ask_if_done.lower() in CS.yes_possibilities:
            print("Great!")
            break
        else:
            print("I didn't quite get that, sorry.")

def main():
    print("Hi my name is EduEd and I will be your guide!\n")
    print("I will ask you a series of questions, please answer honestly\n")
    print("Do not worry if you answer incorrectly, you will be able to change your responses after these questions!")

    CQ.questions_set_1()

    print("Here is your responses: ")
    filtered_dict = {k: v for k, v in CS.saved_questions.items() if v not in ['None', "", CS.no_possibilities]}
    print(filtered_dict)

    checking()

    name = CS.saved_questions.get('First Name', next(iter(CS.saved_questions.values()), 'User'))
    print(f"Based on the information you gave me, {name}, here are some school recommendations!")

    print("\n" + "="*50)
    for i in range(5):
        recs = CS.get_school_recommendations(CS.saved_questions)
        print(f"\n--- School Recommendation {i + 1} ---")
        for k, v in recs.items():
            print(f"{k}: {v}")
    print("="*50)
    # Further code for recommendations would go here


main()
