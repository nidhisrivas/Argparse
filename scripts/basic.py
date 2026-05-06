#!/usr/bin/python3

import os
import sys
import argparse

parser = argparse.ArgumentParser(description='Display a square of a given number.')

## Add positional argument
parser.add_argument("square", type=int, help="Display the square of a given number")
args = parser.parse_args()
print(args.square**2)

#parser.parse_args()

