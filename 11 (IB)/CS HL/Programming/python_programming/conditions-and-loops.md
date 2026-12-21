<span style="font-family:'cascadia code'">

# Conditions and loops

## IF statement
- We can check if a certain statement is true and only execute certain code then --> We can do this with `if`
- Structure of `if`:
```py
if condition:
    print("Hello")
```
- `print("Hello")` will only run if `condition` is true
- `Condition` can be any kind of [expression](expressions.md)
- You can also combine expressions to check multiple things at once:
```py
if condition1 and condition2:
    print("Both condition 1 AND condition 2 are true")

if condition1 or condition2:
    print("At least one of the two conditions is true")

if (condition1 and condition2) and not condition3:
    print("Condition1 and 2 are both true, but conditon3 is false")

```
### Else and elif
- the `else` keyword will run only when the other branches before it didn't run
- the `elif` keyword will run when the `if` branch before it didn't, and also `its own conditions are true`
- Example:
```py
age = int(input("What is your age? "))
if age >= 18:
    print("You can vote")
else:
    print("You can't vote")
```
- If we input any number less than 18 into this program, it will print that we can't vote

# Loops
- Sometimes we want to execute the same (or similar) code multiple times
- `Loops` are useful for this
- There are 2 kinds of loops in python:
  - `While` loop
  - `For` loop

## `While` loop
- While is the simplest of the two loops:
  - The code written inside will execute over and over *while* the condition is true
  - The condition can still be [any expression](expressions.md)
- Its form is like this:
```py
    while condition:
        print("hello world") # Will print over and over again until *condition* becomes false
```
- We can also give a condition that will never be false to create an `infinite loop`:
```py
    # These are two infinite loops
    while 1 == 1:
        print("hello world")

    while True:
        print("hello world")
```
### Using `while` with variables
- Since we can use any expression for the condition of `while`, we can also use a variable
- Let's say we want to add the first 10 numbers
- The naive approach:
```py
s = 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10
# This is generally not great, because
# if we wanted to add the first 100, or 1000 numbers,
# we would have to do a lot more typing
```
- Approach using `while`:
```py
num = 1     # Used for keeping track of which number we are at
s = 0       # Used for storing the sum
goal = 10   # How many numbers to add
while num <= goal:
    s += num
    num += 1

print(s)    # 55
```
- It is a good idea to use `while`, as if we want to add the first 5000 numbers for example, we only have to change one thing (the `goal` variable)

## Example: print("hello world") 5 times
- Naively, we could:
```py
print("hello world")
print("hello world")
print("hello world")
print("hello world")
print("hello world")
```