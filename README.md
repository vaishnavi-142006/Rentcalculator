# Rent Calculator

A simple Python CLI tool to split rent, food, and electricity costs among roommates.

## How it works

The calculator takes the following inputs:

- **Rent** — total rent of the room/flat
- **Food** — total amount spent on food ordered
- **Electricity spent** — total electricity units consumed
- **Charge per unit** — cost per electricity unit
- **Number of persons** — people sharing the room/flat

It computes the total electricity bill as `electricity spent × charge per unit`, then divides the sum of rent, food, and electricity bill equally among all persons.

## Usage

```bash
python Rentcalculator.py
```

Enter the requested values when prompted. The program will output the amount each person has to pay.
