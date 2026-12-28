from collections import defaultdict
 
 
def parse_tuples():
    # Read transition rules from user input until a lone '.' is entered
    transitions = {}
    while True:
        line = input().strip()
        if line == ".":
            break
 
        # Split the line into its five space-separated fields
        parts = line.split()
        if len(parts) != 5:
            print("Invalid input. Enter in format: State ReadSymbol WriteSymbol Move NextState")
            continue
 
        state, read_symbol, write_symbol, move, next_state = parts
        move = move.upper()
 
        # Only L (left) and R (right) are valid head movements
        if move not in ("L", "R"):
            print(f"Invalid move '{move}'. Must be 'L' or 'R'.")
            continue
 
        transitions[(state, read_symbol)] = (next_state, write_symbol, move)
    return transitions
 
 
def print_tape(tape, head, state):
    # Print the current tape contents with the current state shown at the head position
    min_index = min(min(tape.keys(), default=0), head)
    max_index = max(max(tape.keys(), default=0), head)
    tape_str = "".join(tape.get(i, "_") for i in range(min_index, max_index + 1))
    head_pos = head - min_index
    print(tape_str[:head_pos] + f"{{{state}}}" + tape_str[head_pos:])
 
 
def run_turing_machine(transitions, tape_str, initial_state, halt_state, max_iterations):
    # Initialize the tape as a defaultdict so unvisited cells return a blank space
    tape = defaultdict(lambda: "_")
    if not tape_str:
        tape[0] = "_"
    else:
        for i, char in enumerate(tape_str):
            tape[i] = char
 
    head = 0
    state = initial_state
 
    for i in range(max_iterations):
        print_tape(tape, head, state)
 
        # Stop if the machine reaches the designated halt state
        if state == halt_state:
            print("HALTED")
            print(f"Final State: {state}")
            return
 
        # Also halt if no transition exists for the current state/symbol combination
        current_symbol = tape[head]
        if (state, current_symbol) not in transitions:
            print("HALTED")
            print(f"Final State: {state}")
            return
 
        # Apply the transition: write symbol, move head, update state
        next_state, write_symbol, move = transitions[(state, current_symbol)]
        tape[head] = write_symbol
        head += 1 if move == "R" else -1
        state = next_state
 
    # If max iterations is reached without halting, print final tape state
    print_tape(tape, head, state)
    print("Max Iterations Reached")
    print(f"Final State: {state}")
 
 
if __name__ == "__main__":
    print("Enter 5-Tuples (State ReadSymbol WriteSymbol Move NextState). Enter '.' alone to finish.")
    transitions = parse_tuples()
 
    print("\nEnter the initial state: ")
    initial_state = input().strip()
 
    print("\nEnter the halt state: ")
    halt_state = input().strip()
 
    print("\nEnter the initial tape and press enter.")
    tape_str = input().strip()
 
    # Keep prompting until a valid integer is entered
    while True:
        try:
            max_iterations = int(input("\nMaximum Iterations: ").strip())
            break
        except ValueError:
            print("Please enter a valid integer.")
 
    run_turing_machine(transitions, tape_str, initial_state, halt_state, max_iterations)
