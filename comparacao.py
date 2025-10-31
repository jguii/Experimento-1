import random
import time
import matplotlib.pyplot as plt
import mergeSort  


def tempo_quadratico(n, x):
    precos = [random.randint(1, 10000) for _ in range(n)]
    inicio = time.perf_counter()

    
    for i in range(len(precos)):    
        for j in range(len(precos)):
            if precos[i] + precos[j] == x:
                break

    fim = time.perf_counter()
    return fim - inicio


def tempo_logaritmico(n, x):
    precos = [random.randint(1, 10000) for _ in range(n)]
    inicio = time.perf_counter()

    mergeSort.mergeSort(precos, 0, len(precos) - 1)

    def buscaBinaria(lista, alvo):
        esquerda, direita = 0, len(lista) - 1
        while esquerda <= direita:
            meio = (esquerda + direita) // 2
            if lista[meio] == alvo:
                return meio
            elif lista[meio] < alvo:
                esquerda = meio + 1
            else:
                direita = meio - 1
        return -1

    for preco in precos:
        alvo = x - preco
        if buscaBinaria(precos, alvo) != -1:
            break

    fim = time.perf_counter()
    return fim - inicio


# ==============================
# Testes de desempenho
# ==============================
tamanhos = [1000, 5000, 10000, 20000, 40000]
tempos_quad = []
tempos_log = []

X = random.randint(2, 20000)

for n in tamanhos:
    print(f"Testando tamanho {n}...")
    t1 = tempo_quadratico(n, X)
    t2 = tempo_logaritmico(n, X)
    tempos_quad.append(t1)
    tempos_log.append(t2)

# ==============================
# Exibir resultados
# ==============================
plt.plot(tamanhos, tempos_quad, label="O(n²) - Verificação ingênua", marker='o')
plt.plot(tamanhos, tempos_log, label="O(n log n) - Ordenação + Busca Binária", marker='s')
plt.xlabel("Tamanho do vetor (n)")
plt.ylabel("Tempo de execução (s)")
plt.title("Comparação de Desempenho - Análise de Algoritmos")
plt.legend()
plt.grid(True)
plt.show()