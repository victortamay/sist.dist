# Relatório de Resolução: Simulação de Propagação de Fake News

Este documento descreve a transição da simulação sequencial para uma versão paralela/distribuída, focando em melhorar a performance em grandes conjuntos de dados.

## 1. O Problema Original
A simulação original (`FakeNews.py`) utiliza uma abordagem sequencial para atualizar uma grade de pessoas em três estados: **Ignorante**, **Espalhador** e **Inativo**. A cada geração, a regra de transição é aplicada célula a célula, o que se torna um gargalo computacional à medida que o tamanho da grade aumenta.

## 2. A Solução Proposta (Paralelismo)
Para resolver o exercício, foi implementada uma versão utilizando o módulo `multiprocessing` do Python. A estratégia adotada foi a **Decomposição de Domínio**:

*   **Divisão de Tarefas:** A grade é dividida em "faixas" de linhas.
*   **Processamento em Paralelo:** Cada núcleo do processador fica responsável por calcular a próxima geração de uma dessas faixas.
*   **Sincronização:** Após o cálculo, os resultados de cada processo são reunidos para formar a nova grade completa.

### Arquivos Criados:
| Arquivo | Descrição |
| :--- | :--- |
| `FakeNewsParallel.py` | Implementação paralela da simulação. |
| `benchmark.py` | Script para comparar o tempo de execução entre as versões. |

## 3. Resultados do Benchmark
Em uma grade de **400x400** (160.000 células), os resultados obtidos foram:

| Métrica | Versão Sequencial | Versão Paralela |
| :--- | :--- | :--- |
| Tempo de Execução | ~0.57s | ~0.26s |
| **Ganho de Performance** | 1.0x | **~2.15x mais rápido** |

## 4. Conclusão
A implementação paralela demonstra uma melhoria significativa no tempo de resposta. Em sistemas distribuídos reais, essa mesma lógica poderia ser expandida para múltiplos nós em uma rede, utilizando ferramentas como MPI ou frameworks de processamento distribuído.
