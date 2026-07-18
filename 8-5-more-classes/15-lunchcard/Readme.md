# LunchCard

In this exercise you will write a class called `LunchCard`, with the purpose of emulating the functions provided by the cafeteria's debit card.

## Part 1 - The structure of the new class

Please create a new class named `LunchCard`.

First write the constructor for the class. It should take the initial balance available on the card as an argument, and save it as an attribute. This is provided for you in the skeleton below.

Next, write a `__str__` method, which returns a string containing the balance: "The balance is X euros". The available balance should be printed out with one decimal place precision. Please see the example below for usage.

A usage example:

```py
card = LunchCard(50)
print(card)
```

Executing the above should produce the following printout:

Sample output

```txt
The balance is 50.0 euros

```

## Part 2 - Paying for lunch

Please implement the following methods in your LunchCard class:

- `eat_lunch` subtracts 2.60 euros from the balance on the card
- `eat_special` subtracts 4.60 euros from the balance on the card

You can use the following main function to test your class:

```py
card = LunchCard(50)
print(card)

card.eat_lunch()
print(card)

card.eat_special()
card.eat_lunch()
print(card)
```

This should produce the following printout:

Sample output

```txt
The balance is 50.0 euros
The balance is 47.4 euros
The balance is 40.2 euros

```

Make sure the balance is never allowed to reach numbers below zero:

```py
card = LunchCard(4)
print(card)

card.eat_lunch()
print(card)

card.eat_lunch()
print(card)
```

Sample output

```txt
The balance is 4.0 euros
The balance is 1.4 euros
The balance is 1.4 euros

```

If there is not enough money on the card to pay for the lunch, the price of the lunch should not be subtracted from the balance.

## Part 3 - Depositing money on the card

Implement the `deposit_money` method in your LunchCard class.

The method increases the balance on the card by the amount given as an argument.

```py
card = LunchCard(10)
print(card)
card.deposit_money(15)
print(card)
card.deposit_money(10)
print(card)
card.deposit_money(200)
print(card)
```

Sample output

```txt
The balance is 10.0 euros
The balance is 25.0 euros
The balance is 35.0 euros
The balance is 235.0 euros

```

The method should account for arguments below zero by raising an exception of type `ValueError`:

```py
card = LunchCard(10)
card.deposit_money(-10)
```

Sample output

```txt
File "testi.py", line 3, in lunchcard
ValueError: You cannot deposit an amount of money less than zero

```

## Part 4 - Multiple cards

Please write a main function which contains the following sequence of events:

- Create a lunch card for Peter. The initial balance on the card is 20 euros.
- Create a lunch card for Grace. The initial balance on the card is 30 euros.
- Peter eats a special
- Grace eats a regular lunch
- Print out the balance on each card (on separate lines, with the name of the owner at the beginning of the line)
- Peter deposits 20 euros
- Grace eats the special
- Print out the balance on each card (on separate lines, with the name of the owner at the beginning of the line)
- Peter eats a regular lunch
- Peter eats a regular lunch
- Grace deposits 50 euros
- Print out the balance on each card (on separate lines, with the name of the owner at the beginning of the line)

Your main function should print out exactly the following:

Sample output

```txt
Peter: The balance is 15.4 euros
Grace: The balance is 27.4 euros
Peter: The balance is 35.4 euros
Grace: The balance is 22.8 euros
Peter: The balance is 30.2 euros
Grace: The balance is 72.8 euros

```
