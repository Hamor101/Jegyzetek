<span style="font-family:'cascadia code'">

# <span style="color:#fabd2f">Translation
- Machines only understand `machine code`
- Humans are very inefficient at writing machine code --> Humans use human-like languages (e.g Python), which must be `translated`
### Two kinds of translators
- Interpreters
- Compilers

## Interpreters
- Interpreters read a source code file `line by line`
- Translates one instruction at once
- No executable file is created --> The source code file is directly executed by an `interpreter`
### Pros
- Non platform-specific --> We can use one source file on any machine, given that it has an `interpreter`
### Cons
- Less efficient
- Slower

## Ahead-of-time (AOT) Compilers
- The source code is translated at once into an `executable file` (.exe for windows)
- The output can be run `without an interpreter`
### Process
Source code --> Compiler --> Machine code executable --> CPU direct execution


### Pros
- No need for any other program than the executable
- Fast
### Cons
- Platform-specific --> If we want to use our program on another platform we have to `recompile` for that platform

## Bytecode interpreters (VMs)
- Source is compiled to intermediate `bytecode`
- Bytecode is executed by a `virtual machine`

### Pros
- Faster than pure interpreter
### Cons
- VM is needed for interpretation --> High memory requirement
- Still too slow

## Just-in-time (JIT) compilers
- Interprets bytecode in VM, but compiles frequently used code into native machine code
### Pros
- Potentially as fast as AOT compilers
### Cons
- High memory requirement