from x64dbg import Argument, Memory, Register

RSP = Register.GetRSP()
arg_info = Argument.GetInfo(RSP)

if arg_info:
    print(f"Argument Info for RSP (0x{RSP:X}):")
    print(f"  Module: {arg_info.mod}")
    print(f"  RVA Start: 0x{arg_info.rvaStart:X}")
    print(f"  RVA End: 0x{arg_info.rvaEnd:X}")
    print(f"  Manual: {arg_info.manual}")
    print(f"  Instruction Count: {arg_info.instructioncount}")

    # Example: Read the first argument from the stack
    first_arg_addr = RSP + 8  # Assuming the first argument is at RSP + 8
    first_arg_value = Memory.ReadQword(first_arg_addr)
    print(f"First Argument Value: 0x{first_arg_value:X}")

else:
    print("No argument information found for the current RSP.")

"""Test script for x64dbg typing"""