# IAS Processor Simulator and Assembler

A Python model of a simplified IAS (von Neumann) computer, with its own assembler. Built for EG 212 Computer Architecture at IIIT Bangalore.

## Team

- Sahas Sangal (IMT2023556)
- Shivam Pandya (IMT2023091)
- Paritosh Tiwari (IMT2023123)

## Files

| File | Purpose |
|---|---|
| `assembler.py` | Converts assembly into machine code |
| `processor.py` | Simulates the processor |
| `Asm_langx.txt` | Sum of digits, in assembly |
| `Asm_langx2.txt` | Factorial, in assembly |
| `SumOFDigits.cpp`, `factorial.cpp` | C++ reference versions of the two programs |

## Requirements

Python 3.6 or later. No external packages.

## Running

Assembly is a two-step process: assemble, then simulate.

### Sum of digits

```bash
python3 assembler.py Asm_langx.txt
python3 processor.py MACHINE_CODE --mem 32=69069 33=0 16=0 17=10
```

Result: `30`. Change `32=` to try another number.

| Address | Initial value |
|---|---|
| 32 | n (the input) |
| 33 | 0 (running sum) |
| 16 | 0 (constant) |
| 17 | 10 (constant) |

### Factorial

```bash
python3 assembler.py Asm_langx2.txt
python3 processor.py MACHINE_CODE --mem 16=1 32=8 33=1
```

Result: `40320`. Change `32=` to try another number (0 to 10).

| Address | Initial value |
|---|---|
| 16 | 1 (constant) |
| 32 | n (the input) |
| 33 | 1 (running product) |

The assembler writes `MACHINE_CODE` by default. Use `-o FILE` to choose another name. The simulator prints `M[32]` and `M[33]` as it runs, then the final accumulator value.

## Architecture

- **Components:** ALU, AC, MQ, MBR, IBR, IR, MAR, PC and main memory.
- **Memory:** 128 words of 24 bits each.
- **Instructions:** 12 bits (5-bit opcode, 7-bit address), two per word: left then right.
- **Numbers:** signed 24-bit two's complement (-8,388,608 to 8,388,607).
- **Cycle:** fetch, then decode and execute for the left instruction, then the right. A taken jump changes this order.
- **Memory layout:** 16-31 buffer, 32-63 program data, 64-127 instructions. Programs load from address 65, and `END$64` halts.

## Assembly syntax

One instruction per line, written as `OPCODE$address`, with an optional comment after `;`. Instructions without an operand keep the `$`, as in `NOT$`. Blank lines are ignored.

```
LOAD$32;     // AC = M[32]
DIV$17;      // MQ = AC / M[17], AC = remainder
```

## Instruction set

| Instruction | Opcode | Operation |
|---|---|---|
| `LOAD$X` | 10101 | AC = M[X] |
| `STORE$X` | 00001 | M[X] = AC |
| `LOAD_MQ$` | 00110 | AC = MQ |
| `LOAD_MQ_M$X` | 00101 | MQ = M[X] |
| `ADD$X` | 01011 | AC = AC + M[X] |
| `SUB$X` | 01100 | AC = AC - M[X] |
| `MUL$X` | 01101 | AC x M[X]; upper half in MQ, lower half in AC |
| `DIV$X` | 01110 | AC / M[X]; quotient in MQ, remainder in AC |
| `JUMP_L$X` | 10100 | Jump to the left instruction of word X |
| `JUMP_R$X` | 10011 | Jump to the right instruction of word X |
| `JUMP_L+1$X` | 00111 | Jump left to X if AC = 1 |
| `JUMP_R+1$X` | 01000 | Jump right to X if AC = 1 |
| `COMPARE_1$X` * | 00100 | AC = 1 if M[X] > AC, else 0 |
| `COMPARE_2$X` * | 11010 | AC = 1 if M[X] < AC, else 0 |
| `AND$X` * | 10000 | Logical AND of AC and M[X] (1 or 0) |
| `OR$X` * | 10001 | Logical OR of AC and M[X] (1 or 0) |
| `NOT$` * | 10010 | AC = 1 if AC = 0, else 0 |
| `END$64` * | 01111 | Stop execution |

\* Instructions we added.

## Differences from the original IAS machine

- 24-bit words and 5-bit opcodes, instead of 40-bit words and 8-bit opcodes.
- 128 memory locations instead of 4096.
- `MUL` multiplies AC (not MQ) by M[X], and keeps the lower half in AC.
- Fetch, decode and execute are modelled in software, not at gate level.

## Limitations

- Results outside the 24-bit range wrap around without a warning.
- Division truncates towards zero. Dividing by zero raises an error.
- The sample programs expect non-negative input.

## Changes since the course submission

- Fixed a lost bit in multiplication.
- Added negative numbers using two's complement.
- Changed `DIV` to standard IAS operand order and updated the digit-sum program.
- Added command-line arguments and assembler error messages.
