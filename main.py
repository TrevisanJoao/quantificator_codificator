#Sequência de amostras:
#[2,7; 0,3; -2,2; 1,3; 3,3] V (faixa de operação de -3,4 V a +3,4 V)

# fórmula de intervalo de quatização
# Delta = (Vmax - Vmin)/L
# V = amplitude
# L = quantidade de níveis de quantização.

# Considerando 8 intervalos e faixa de operação = -3,4 V a +3,4 V
# Delta = (3,4 - {-3.4})/8 = 0.85v

#intervalos:
# 1 = -3.4 até -2.55
# 2 = -2.55 até -1.7
# 3 = -1.7 até -0.85
# 4 = -0.85 até 0
# 5 = 0 até 0.85
# 6 = 0.85 até 1.7
# 7 = 1.7 até 2.55
# 8 = 2.55 até 3.4

#ponto médio
# 1 = -2.975
# 2 = -2.125
# 3 = -1.275
# 4 = -0.425
# 5 = 0.425
# 6 = 1.275
# 7 = 2.125
# 8 = 2.975

# regra para os limites de intervalo:
# sempre utilizar o intervalo superior

#associassao dos niveis ao codigo binario:
# 1 = 000
# 2 = 001
# 3 = 010
# 4 = 011
# 5 = 100
# 6 = 101
# 7 = 110
# 8 = 111

import quantificator
import codificator
import tables

def main():
    samples = [2.7, 0.3, -2.2, 1.3, 3.3]

    quantified_sampels =  quantificator.quantify(samples)
    codified_samples = codificator.codify(quantified_sampels)
    result = "".join(codified_samples)

    print("================================")
    print("Quantified samples: ", quantified_sampels)
    print("Codified samples: ", codified_samples)
    print("Binary: ", result)
    print("================================")

    tables.display_quantization_table(samples, quantified_sampels, codified_samples)
    tables.plot_quantization(samples, quantified_sampels, codified_samples)

    return None

if 1 == 1:
    main()