# Perceptron AND Gate

## Overview

This project implements a Single-Layer Perceptron from scratch using Python and NumPy to classify the AND logic gate. The perceptron learns from binary input-output pairs and adjusts its weights during training to correctly predict the output.

## Objective

* Understand the fundamentals of neural networks.
* Implement the Perceptron Learning Algorithm.
* Train a model on linearly separable data.
* Demonstrate classification using the AND logic gate.

## AND Gate Truth Table

| Input A | Input B | Output |
| ------- | ------- | ------ |
| 0       | 0       | 0      |
| 0       | 1       | 0      |
| 1       | 0       | 0      |
| 1       | 1       | 1      |

## Technologies Used

* Python 3
* NumPy

## Project Structure

perceptron-and-gate/

├── and_gate.py

├── README.md

└── requirements.txt

## How It Works

1. Initialize weights and bias.
2. Feed training data to the perceptron.
3. Calculate predictions using the activation function.
4. Compute error between predicted and actual outputs.
5. Update weights and bias using the Perceptron Learning Rule.
6. Repeat for multiple training epochs until the model learns the AND gate.

## How to Run

Install NumPy:

pip install numpy

Run the program:

python and_gate.py

## Sample Output

Weights: [0.2 0.1]

Bias: -0.2

Predictions:

[0 0] -> 0

[0 1] -> 0

[1 0] -> 0

[1 1] -> 1

## Learning Outcomes

* Perceptron Architecture
* Supervised Learning
* Binary Classification
* Weight and Bias Optimization
* Logic Gate Implementation

## Author

Krishnendup K

Machine Learning Internship Project
