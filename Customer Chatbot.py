"""Nova: a rule-based customer-assistance chatbot demonstration.

This demo collects responses locally. It does not submit real returns,
replacement requests, feedback, or support tickets to a company.
"""


def ask_yes_no(prompt):
    while True:
        answer = input(prompt).strip().casefold()
        if answer in {"yes", "no"}:
            return answer
        print("Please enter yes or no.")


def ask_choice(prompt, choices):
    while True:
        answer = input(prompt).strip().casefold()
        if answer in choices:
            return answer
        print("Please choose one of: " + ", ".join(choices))


def main():
    print("Hello, I am Nova!")
    name = input("What should I call you? ").strip() or "there"
    print(f"Hi, {name}! Nice to meet you.")

    recent_order = ask_yes_no("Was your order placed within the last week? ")
    if recent_order == "no":
        print("For assistance with older orders, please contact the retailer's official support channel.")
        return

    order_id = input("Please enter the product ID: ").strip()
    if not order_id:
        print("A product ID is required for this demonstration.")
        return

    print("\nWhat can I help you with?")
    print("1. Feedback\n2. Return\n3. Replace\n4. Other")
    choice = ask_choice("Choose 1, 2, 3 or 4: ", {"1", "2", "3", "4"})

    if choice == "1":
        feedback = input("Please enter your feedback: ").strip()
        if feedback:
            print("Thank you. Your feedback has been recorded in this local demo.")
        else:
            print("No feedback was entered.")

    elif choice in {"2", "3"}:
        action = "return" if choice == "2" else "replacement"
        reason_options = {"1": "Size issue", "2": "Quality issue" if choice == "2" else "Damaged item", "3": "Other"}
        print("Select a reason:")
        for key, label in reason_options.items():
            print(f"{key}. {label}")
        reason_choice = ask_choice("Choose 1, 2 or 3: ", set(reason_options))
        details = input("Please add any details: ").strip()
        print(f"Your {action} details have been collected in this demonstration.")
        print("No real request has been submitted to a retailer.")

    else:
        query = input("How can I help you? ").strip()
        print("This demo cannot access live order information.")
        print("Please use the retailer's official support channel for assistance.")

    if ask_yes_no("Do you need more help? ") == "no":
        print(f"It was good assisting you, {name}.")
    else:
        print("Please restart the demonstration to explore another option.")


if __name__ == "__main__":
    main()
