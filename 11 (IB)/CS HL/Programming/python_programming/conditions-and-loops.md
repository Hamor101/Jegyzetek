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

- Example: Only people older than 18 can buy alcohol, so:
```py
age = int(input("What is your age? "))
if age >= 18:
    print("You can buy alcohol")
else:
    print("You can't buy alcohol :(")
```
- If we input any number less than 18 into this program, it will print that we can't buy alcohol
- 