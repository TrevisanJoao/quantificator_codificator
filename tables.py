import matplotlib.pyplot as plt

def display_quantization_table(voltages, quantized_levels, binary_codes):

    # Quantization intervals
    intervals = [
        (-3.4, -2.55),
        (-2.55, -1.7),
        (-1.7, -0.85),
        (-0.85, 0),
        (0, 0.85),
        (0.85, 1.7),
        (1.7, 2.55),
        (2.55, 3.4)
    ]

    # Representative values (midpoints)
    representative_values = [
        -2.975, -2.125, -1.275, -0.425,
        0.425, 1.275, 2.125, 2.975
    ]

    # Table data
    data = []

    for i in range(len(voltages)):

        level = quantized_levels[i]
        voltage = voltages[i]

        lower, upper = intervals[level - 1]
        interval = f"{lower} to {upper}"

        # Quantization error
        error = voltage - representative_values[level - 1]

        data.append([
            i,
            voltage,
            interval,
            level,
            round(error, 4),
            binary_codes[i]
        ])

    # Table column names
    columns = [
        "Sample Index",
        "Original Voltage (V)",
        "Interval",
        "Quantized Level",
        "Quantization Error (V)",
        "Binary Code"
    ]

    # Displaying the table
    fig, ax = plt.subplots(figsize=(14, 5))
    ax.axis('tight')
    ax.axis('off')

    table = ax.table(
        cellText=data,
        colLabels=columns,
        loc='center',
        cellLoc='center'
    )

    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2)

    plt.title("Signal Quantization Table", pad=20)
    plt.tight_layout()
    plt.show()


def plot_quantization(voltages, quantized_levels, binary_codes):

    # Representative voltage values
    representative_values = [
        -2.975, -2.125, -1.275, -0.425,
        0.425, 1.275, 2.125, 2.975
    ]

    # Convert quantized levels into voltage values
    quantized_voltages = [
        representative_values[level - 1]
        for level in quantized_levels
    ]

    # Sampling instants
    samples = list(range(len(voltages)))

    # Original signal plot
    plt.figure(figsize=(10, 5))

    plt.stem(samples, voltages)

    plt.title("Original Signal Samples")
    plt.xlabel("Sampling Instant")
    plt.ylabel("Voltage (V)")
    plt.xticks(samples)
    plt.grid(True)

    plt.tight_layout()
    plt.show()

    # Quantized signal plot
    plt.figure(figsize=(10, 5))

    plt.stem(samples, quantized_voltages)

    plt.title("Quantized Signal Samples")
    plt.xlabel("Sampling Instant")
    plt.ylabel("Quantized Voltage (V)")
    plt.xticks(samples)
    plt.yticks(representative_values)
    plt.grid(True)

    # Display quantization levels
    for i in range(len(samples)):

        # Position level numbers
        if i == len(samples) - 1:
            offset = (-10, 0)
            alignment = 'right'
        else:
            offset = (10, 0)
            alignment = 'left'

        plt.annotate(
            f"{quantized_levels[i]}",
            (samples[i], quantized_voltages[i]),
            textcoords="offset points",
            xytext=offset,
            ha=alignment,
            va='center'
        )

    plt.tight_layout()
    plt.show()