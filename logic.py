def get_truth_value(prop_name):
    """Ask the user for truth value of a proposition."""
    while True:
        value = input(f"Is '{prop_name}' True or False? (T/F): ").strip().upper()
        if value == 'T':
            return True
        elif value == 'F':
            return False
        else:
            print("Invalid input! Please enter T or F.")

def main():
    print("=== Advanced Propositional Logic Evaluator ===")

    # Step 1: Get propositions from the user
    propositions = {}
    n = int(input("How many propositions do you want to enter? "))
    for i in range(n):
        prop = input(f"Enter name of proposition {i+1}: ").strip()
        propositions[prop] = get_truth_value(prop)

    # Step 2: Let user enter a logical expression using AND, OR, NOT
    print("\nEnter a logical expression using proposition names and operators:")
    print("Use 'and', 'or', 'not', parentheses '(' and ')'. Example: (P and Q) or not R")
    expr = input("Logical Expression: ")

    try:
        # Evaluate the expression safely using the propositions dictionary
        result = eval(expr, {}, propositions)
        print(f"\nThe result of the expression '{expr}' is: {result}")
    except Exception as e:
        print("Error evaluating the expression. Make sure syntax is correct.")
        print("Details:", e)

if __name__ == "__main__":
    main()