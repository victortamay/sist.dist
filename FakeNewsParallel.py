"""
Simulação Paralela de Propagação de Fake News
Utilizando o módulo multiprocessing para distribuir a carga de trabalho.
"""

import random
import time
import multiprocessing
from copy import deepcopy

# Estados
IGNORANTE = 0
ESPALHADOR = 1
INATIVO = 2

def criar_grade(linhas, colunas, percentual_espalhadores=0.02, semente=42):
    random.seed(semente)
    grade = [[IGNORANTE for _ in range(colunas)] for _ in range(linhas)]
    total_celulas = linhas * colunas
    total_espalhadores = int(total_celulas * percentual_espalhadores)

    for _ in range(total_espalhadores):
        i = random.randint(0, linhas - 1)
        j = random.randint(0, colunas - 1)
        grade[i][j] = ESPALHADOR
    return grade

def contar_vizinhos_espalhadores(grade, i, j):
    linhas = len(grade)
    colunas = len(grade[0])
    total = 0
    for di in [-1, 0, 1]:
        for dj in [-1, 0, 1]:
            if di == 0 and dj == 0:
                continue
            ni = i + di
            nj = j + dj
            if 0 <= ni < linhas and 0 <= nj < colunas:
                if grade[ni][nj] == ESPALHADOR:
                    total += 1
    return total

def processar_faixa(args):
    """
    Processa uma faixa de linhas da grade.
    """
    inicio_linha, fim_linha, grade, limiar_convencimento = args
    linhas = len(grade)
    colunas = len(grade[0])
    novas_linhas = []

    for i in range(inicio_linha, fim_linha):
        nova_linha = []
        for j in range(colunas):
            estado_atual = grade[i][j]
            novo_estado = estado_atual

            if estado_atual == IGNORANTE:
                vizinhos = contar_vizinhos_espalhadores(grade, i, j)
                if vizinhos >= limiar_convencimento:
                    novo_estado = ESPALHADOR
            elif estado_atual == ESPALHADOR:
                novo_estado = INATIVO
            
            nova_linha.append(novo_estado)
        novas_linhas.append(nova_linha)
    
    return novas_linhas

def proxima_geracao_paralela(pool, grade, num_processos, limiar_convencimento=2):
    linhas = len(grade)
    tamanho_faixa = linhas // num_processos
    tarefas = []

    for p in range(num_processos):
        inicio = p * tamanho_faixa
        # O último processo pega o resto das linhas
        fim = linhas if p == num_processos - 1 else (p + 1) * tamanho_faixa
        tarefas.append((inicio, fim, grade, limiar_convencimento))

    resultados = pool.map(processar_faixa, tarefas)
    
    # Reconstrói a grade a partir dos resultados dos processos
    nova_grade = []
    for resultado in resultados:
        nova_grade.extend(resultado)
    
    return nova_grade

def contar_estados(grade):
    contagem = {IGNORANTE: 0, ESPALHADOR: 0, INATIVO: 0}
    for linha in grade:
        for celula in linha:
            contagem[celula] += 1
    return contagem

def executar_simulacao_paralela(
    linhas=100,
    colunas=100,
    geracoes=50,
    percentual_espalhadores=0.02,
    limiar_convencimento=2,
    num_processos=None
):
    if num_processos is None:
        num_processos = multiprocessing.cpu_count()

    grade = criar_grade(linhas, colunas, percentual_espalhadores)

    print(f"=== SIMULAÇÃO PARALELA DE PROPAGAÇÃO DE FAKE NEWS ===")
    print(f"Tamanho da grade: {linhas} x {colunas} ({linhas*colunas:,} pessoas)")
    print(f"Processos utilizados: {num_processos}")
    
    inicio = time.time()

    with multiprocessing.Pool(processes=num_processos) as pool:
        for geracao in range(geracoes):
            grade = proxima_geracao_paralela(pool, grade, num_processos, limiar_convencimento)
            contagem = contar_estados(grade)
            
            print(f"Geração {geracao + 1:03d} | Espalhadores: {contagem[ESPALHADOR]:>10,}")

            if contagem[ESPALHADOR] == 0:
                print("\nA propagação terminou: não há mais espalhadores.")
                break

    fim = time.time()
    tempo_total = fim - inicio

    print(f"\n=== RESULTADO FINAL ===")
    print(f"Tempo total de execução: {tempo_total:.4f} segundos")
    
    contagem_final = contar_estados(grade)
    total = linhas * colunas
    print(f"Ignorantes finais: {contagem_final[IGNORANTE]:,} ({contagem_final[IGNORANTE] / total * 100:,.2f}%)")
    print(f"Espalhadores finais: {contagem_final[ESPALHADOR]:,} ({contagem_final[ESPALHADOR] / total * 100:,.2f}%)")
    print(f"Inativos finais: {contagem_final[INATIVO]:,} ({contagem_final[INATIVO] / total * 100:,.2f}%)")

if __name__ == "__main__":
    # Aumentando o tamanho da grade para notar a diferença de performance
    executar_simulacao_paralela(
        linhas=400,
        colunas=400,
        geracoes=100,
        percentual_espalhadores=0.05,
        limiar_convencimento=3
    )
