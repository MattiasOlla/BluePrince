# Blue Prince

This is a small Python script for solving the [Family Core Cipher Puzzle](https://blue-prince.fandom.com/wiki/Family_Core_Cipher_Puzzle) in the game Blue Prince.

## The solution

The basic algorithm to solve this puzzle is

1. Convert all letters to numbers, using `A = 1`, `B = 2`, etc.
2. For each four letter word, take the four numbers and compute the "numeric core"
   - The numeric core is computed by combining the four numbers with the four basic arithmetic operations `+`, `-`, `*`, and `/`. `+` is always the first number, so we have left to permutate the remaining three.
   - As is generally done in Blue Prince, all calculations are performed left to right, disregarding the order of operations.
   - In the script, we do this by generating all possible permutations, filtering out the ones not resulting in a positive integer,[^1] and taking the minium value
3. Using these numbers, convert back to letters

[^1]: There is one case in the puzzle where there technically is a valid smaller solution. We exclude that one by adding the somewhat arbitrary rule that the intermediate results may contain halves, but not any larger denominators.

## Running

This script needs no third party dependencies. To run it, simply run

```shell
python family_core_puzzle.py
```
