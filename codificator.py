
def codify(quantified_array):
    codification = {
        1: "000",
        2: "001",
        3: "010",
        4: "011",
        5: "100",
        6: "101",
        7: "110",
        8: "111"
    }

    # Codificação
    codigo_binario = []

    binary_code = []
    for number in quantified_array:
        binary_code.append(codification[number])

    return binary_code