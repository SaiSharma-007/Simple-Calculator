import sys
from .core import Calculator

def main():
    calc = Calculator()
    print("Welcome to the Calculator CLI")
    print("Type 'exit' or 'quit' to close")
    print("Type 'history' to view calculation history")
    print("Memory commands: M+, M-, MR")

    while True:
        try:
            user_input = input("calc> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting...")
            break

        if user_input.lower() in ['exit', 'quit']:
            break

        if not user_input:
            continue

        if user_input.lower() == 'history':
            history = calc.get_history()
            if not history:
                print("No history.")
            else:
                for entry in history:
                    print(entry)
            continue

        if user_input.startswith("M+"):
            val_str = user_input[2:].strip()
            if val_str:
                res = calc.evaluate(val_str)
                if isinstance(res, (int, float)):
                    calc.memory_add(res)
                    print(f"Memory added. Current memory: {calc.memory_recall()}")
                else:
                    print(res)
            continue

        if user_input.startswith("M-"):
            val_str = user_input[2:].strip()
            if val_str:
                res = calc.evaluate(val_str)
                if isinstance(res, (int, float)):
                    calc.memory_subtract(res)
                    print(f"Memory subtracted. Current memory: {calc.memory_recall()}")
                else:
                    print(res)
            continue

        if user_input.lower() == 'mr':
            print(f"Memory: {calc.memory_recall()}")
            continue

        result = calc.evaluate(user_input)
        print(result)

if __name__ == '__main__':
    main()
