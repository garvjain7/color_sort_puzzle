def print_stacks(stacks):
    print("\nCurrent Stacks:")
    for i, stack in enumerate(stacks):
        print(f"Stack {i+1}: {stack}")

def confirm_menu():
    while True:
        print("⚠ You will lose current progress.")
        choice = input("Go back to menu? (yes/no): ").strip().lower()
        if choice in ["yes", "no"]:
            return choice == "yes"
        else:
            print("❌ Please answer yes or no.")
