# Turing Machine Simulator

A command-line Turing machine simulator in Python. You define the machine as a list of 5-tuple rules, give it a starting tape, and it prints the tape after every step until the machine halts.

No external packages are needed. It runs on Python 3.

## Quick start

```bash
python turing.py
```

The program asks for five things in this order:

1. **Rules**, one per line. Enter `.` on its own line to finish.
2. **Initial state.** The state the machine starts in, such as `q0`.
3. **Halt state.** The state that stops the machine, such as `halt`.
4. **Initial tape.** The starting symbols, such as `1011`. The head starts on the first symbol.
5. **Maximum iterations.** A step limit, so a machine that never halts still stops.

## Writing rules

Each rule is five fields separated by spaces:

```
State  ReadSymbol  WriteSymbol  Move  NextState
```

| Field | Meaning | Example |
|---|---|---|
| State | The state this rule applies in. Any name without spaces. | `q0` |
| ReadSymbol | The symbol under the head that triggers this rule | `1` |
| WriteSymbol | The symbol written over it | `0` |
| Move | `L` moves the head left and `R` moves it right | `R` |
| NextState | The state the machine moves to | `q1` |

So `q0 1 0 R q1` reads as: *in state q0, when the head sees a 1, write 0, move right and go to q1.*

**Blank cells.** The tape is infinite in both directions. Every cell that was never written is blank, shown as `_`. Use `_` in a rule to read or write a blank.

## When the machine stops

The machine stops when the first of these happens:

| Condition | Output |
|---|---|
| It enters the halt state | `HALTED` |
| No rule matches the current state and symbol | `HALTED` |
| It reaches the maximum number of iterations | `Max Iterations Reached` |

It always prints the final state last.

## Reading the output

Each line shows the tape with the current state in braces, placed just before the cell under the head:

```
10{q1}10_
```

Here the machine is in state `q1`, and the head is on the second `1`.

## Example: add 1 to a binary number

The machine walks right to the end of the number, then carries a 1 back to the left.

**Rules**
```
q0 0 0 R q0
q0 1 1 R q0
q0 _ _ L q1
q1 1 0 L q1
q1 0 1 L halt
q1 _ 1 L halt
.
```

- `q0` skips right over the digits and turns around at the first blank.
- `q1` is the carry. A 1 becomes 0 and the carry keeps moving left. A 0 or a blank becomes 1, and the machine halts.

**Input**
```
Initial state: q0
Halt state: halt
Tape: 1011
Maximum iterations: 20
```

**Output** (1011 is 11, so the result is 12, which is 1100)
```
{q0}1011
1{q0}011
10{q0}11
101{q0}1
1011{q0}_
101{q1}1_
10{q1}10_
1{q1}000_
{halt}1100_
HALTED
Final State: halt
```

Try the tape `111` with the same rules. The carry runs past the left edge, and the result is `1000`.

## Common mistakes

| What happened | Why | Fix |
|---|---|---|
| `Invalid move` | The fourth field is not `L` or `R` | Check the field order: State, Read, Write, Move, Next |
| `Invalid input` | The rule does not have exactly five fields | Put a space between every field |
| It halts on the first line | The initial state is the same as the halt state | Use a separate halt state such as `halt` |
| It halts on the first line | The initial state does not match any rule | Use the state names from your rules, such as `q0` instead of `0` |
| `Max Iterations Reached` | The step limit ran out first | Raise the limit, or check for a loop in your rules |
