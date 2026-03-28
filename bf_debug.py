#!/usr/bin/env python3
"""bf_debug - Brainfuck debugger with step-by-step execution."""
import sys

def debug(code, max_steps=10000, breakpoints=None):
    tape = [0]*100; ptr = 0; ip = 0; steps = 0; out = []
    bps = set(breakpoints or [])
    jumps = {}; stack = []
    for i, c in enumerate(code):
        if c == '[': stack.append(i)
        elif c == ']': j = stack.pop(); jumps[j] = i; jumps[i] = j
    while ip < len(code) and steps < max_steps:
        c = code[ip]
        if ip in bps or '--step' in sys.argv:
            visible = tape[max(0,ptr-3):ptr+4]
            ptr_vis = min(ptr, 3)
            cells = ' '.join(f'[{v}]' if i==ptr_vis else f' {v} ' for i,v in enumerate(visible))
            print(f"  Step {steps} | IP={ip} '{c}' | ptr={ptr} | {cells} | out={''.join(out)}")
            if '--step' in sys.argv: input("  [Enter to continue]")
        if c == '>': ptr += 1
        elif c == '<': ptr = max(0, ptr-1)
        elif c == '+': tape[ptr] = (tape[ptr]+1)%256
        elif c == '-': tape[ptr] = (tape[ptr]-1)%256
        elif c == '.': out.append(chr(tape[ptr]))
        elif c == '[' and tape[ptr]==0: ip = jumps[ip]
        elif c == ']' and tape[ptr]!=0: ip = jumps[ip]
        ip += 1; steps += 1
    print(f"\n  Output: {''.join(out)}")
    print(f"  Steps: {steps} | Final ptr: {ptr}")
    print(f"  Tape[0:10]: {tape[:10]}")

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: bf_debug.py FILE [--step] [--bp 5,10,15] [--max N]"); return
    if args[0] == '-e': code = args[1]
    else: code = open(args[0]).read()
    code = ''.join(c for c in code if c in '><+-.,[]')
    bps = [int(x) for x in args[args.index('--bp')+1].split(',')] if '--bp' in args else []
    max_s = int(args[args.index('--max')+1]) if '--max' in args else 10000
    debug(code, max_s, bps)

if __name__ == '__main__': main()
