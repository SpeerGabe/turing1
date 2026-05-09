# Turing Machine Simulator
 
A Turing machine simulator written in Python. Accepts user-defined 5-tuple transition rules, runs them on an input tape, and prints the tape state after each step.
 
## How It Works
 
A Turing machine consists of:
- An infinite tape of symbols
- A read/write head that moves left or right
- A set of states and transition rules
Each transition is a 5-tuple: `CurrentState ReadSymbol WriteSymbol Move(L/R) NextState`
 
## How to Run
 
```bash
python turing.py
```
 
Enter transitions one per line, then `.` to finish:
```
q0 0 1 R q1
q1 1 0 L q0
.
```
 
Then enter your initial state, halt state, tape contents, and max iterations.
 
## Example — Binary Incrementer
 
```
Transitions:
q0 0 1 R halt
q0 1 0 R q0
.
Initial state: q0
Halt state: halt
Tape: 101
```
 
```
Output:
{q0}101
1{q0}01
10{q0}1
101{halt}
HALTED
Final State: halt
```
 
## Input Format
 
| Field | Description |
|---|---|
| State | Single character (e.g. `q0`) |
| Read Symbol | Character to match on tape |
| Write Symbol | Character to write to tape |
| Move | `L` (left) or `R` (right) |
| Next State | State to transition to |
