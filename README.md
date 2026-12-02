# Signal Quantization and Binary Encoding

## Description

This project implements a simple signal quantization and binary encoding system using Python.

It takes a sequence of voltage samples, classifies each sample into one of eight quantization levels, converts those levels into 3-bit binary codes, and displays the results in a table and graphical representations.

## Configuration

- **Operating range:** -3.4 V to +3.4 V
- **Number of quantization levels:** 8
- **Quantization interval (Δ):** 0.85 V
- **Bits per sample:** 3
- **Quantization method:** Midpoint representation
- **Boundary rule:** Values exactly on an interval boundary are assigned to the upper interval.

## Project Structure

    project/
    ├── main.py
    ├── quantificator.py
    ├── codificator.py
    └── tables.py

### Modules

- **main.py:** Defines the input samples and coordinates the quantization, encoding, and visualization processes.
- **quantificator.py:** Assigns each voltage sample to one of the eight quantization levels.
- **codificator.py:** Converts each quantization level into its corresponding 3-bit binary code.
- **tables.py:** Generates a quantization results table and plots the original and quantized signals using Matplotlib.

## Quantization Levels

| Level | Voltage Interval (V) | Representative Value (V) | Binary Code |
|---|---|---|---|
| 1 | [-3.4, -2.55) | -2.975 | 000 |
| 2 | [-2.55, -1.7) | -2.125 | 001 |
| 3 | [-1.7, -0.85) | -1.275 | 010 |
| 4 | [-0.85, 0) | -0.425 | 011 |
| 5 | [0, 0.85) | 0.425 | 100 |
| 6 | [0.85, 1.7) | 1.275 | 101 |
| 7 | [1.7, 2.55) | 2.125 | 110 |
| 8 | [2.55, 3.4] | 2.975 | 111 |

## Requirements

- Python 3
- Matplotlib

Install Matplotlib using:

    pip install matplotlib

## How to Run

1. Make sure all four Python files are in the same directory.
2. Open a terminal in the project directory.
3. Run the main program:

    python main.py

## Output

The program displays:

1. **Quantized samples:** The quantization level assigned to each input voltage.
2. **Binary codes:** The 3-bit binary representation of each quantization level.
3. **Binary sequence:** The concatenation of all binary codes.
4. **Quantization table:** Displays the original voltage, interval, quantization level, quantization error, and binary code for each sample.
5. **Signal plots:** Displays the original voltage samples and their corresponding quantized values.

## Example Input

    samples = [2.7, 0.3, -2.2, 1.3, 3.3]

The program processes these samples and generates their corresponding quantization levels and binary representation.
