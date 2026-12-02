
def quantify(samples):

    quantified_samples = []
    for i in range(len(samples)):
        if -3.4 <= samples[i] < -2.55:
            quantified_samples.append(1)
        elif -2.55 <= samples[i] < -1.7:
            quantified_samples.append(2)
        elif -1.7 <= samples[i] < -0.85:
            quantified_samples.append(3)
        elif -0.85 <= samples[i] < 0:
            quantified_samples.append(4)
        elif 0 <= samples[i] < 0.85:
            quantified_samples.append(5)
        elif 0.85 <= samples[i] < 1.7:
            quantified_samples.append(6)
        elif 1.7 <= samples[i] < 2.55:
            quantified_samples.append(7)
        elif 2.55 <= samples[i] <= 3.4:
            quantified_samples.append(8)

    return quantified_samples