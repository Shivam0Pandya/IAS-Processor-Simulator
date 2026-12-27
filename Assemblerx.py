import argparse
import sys

OPCODES = {
    'LOAD': '10101', 'STORE': '00001', 'COMPARE_1': '00100',
    'LOAD_MQ_M': '00101', 'LOAD_MQ': '00110', 'JUMP_L+1': '00111',
    'JUMP_R+1': '01000', 'ADD': '01011', 'SUB': '01100',
    'MUL': '01101', 'DIV': '01110', 'END': '01111',
    'AND': '10000', 'OR': '10001', 'NOT': '10010',
    'JUMP_R': '10011', 'JUMP_L': '10100', 'COMPARE_2': '11010'
}


def assemble_line(line):
    """Return the 12-bit machine code for a line, or None if it has no instruction."""
    instruction = line.split(';')[0].strip()  # drop the comment
    if not instruction:
        return None
    if instruction.count('$') != 1:
        raise ValueError(f"expected OPCODE$address, got '{instruction}'")

    opcode, address = (part.strip() for part in instruction.split('$'))
    if opcode not in OPCODES:
        raise ValueError(f"unknown opcode '{opcode}'")

    address = address or '0'  # instructions such as NOT$ take no address
    if not address.isdecimal() or int(address) > 127:
        raise ValueError(f"address must be a number from 0 to 127, got '{address}'")

    return OPCODES[opcode] + format(int(address), '07b')


def main():
    parser = argparse.ArgumentParser(description="IAS assembler")
    parser.add_argument("source", help="assembly program")
    parser.add_argument("-o", "--output", default="MACHINE_CODE",
                        help="machine code file (default: MACHINE_CODE)")
    args = parser.parse_args()

    machine_code = []
    with open(args.source) as source:
        for number, line in enumerate(source, start=1):
            try:
                code = assemble_line(line)
            except ValueError as error:
                sys.exit(f"{args.source}, line {number}: {error}")
            if code:
                machine_code.append(code)

    with open(args.output, 'w') as output:
        output.writelines(code + '\n' for code in machine_code)


if __name__ == "__main__":
    main()
