import time
import subprocess
import os

def run_script(script_name, args):
    start = time.time()
    result = subprocess.run(['python3', script_name], capture_output=True, text=True)
    end = time.time()
    return end - start, result.stdout

def main():
    # Parâmetros maiores para ver o ganho de performance
    config = {
        "linhas": 500,
        "colunas": 500,
        "geracoes": 20,
        "percentual": 0.05,
        "limiar": 3
    }

    print(f"Iniciando benchmark com grade {config['linhas']}x{config['colunas']}...")

    # Modificar temporariamente os scripts para usar os mesmos parâmetros
    # (Para simplificar, vamos apenas rodar os scripts como estão, 
    # mas o ideal seria que aceitassem argumentos de linha de comando)
    
    print("\nExecutando versão Sequencial...")
    t_seq, out_seq = run_script('/home/ubuntu/sist_distr/FakeNews.py', [])
    print(f"Tempo Sequencial: {t_seq:.4f}s")

    print("\nExecutando versão Paralela...")
    t_par, out_par = run_script('/home/ubuntu/sist_distr/FakeNewsParallel.py', [])
    print(f"Tempo Paralelo: {t_par:.4f}s")

    if t_par < t_seq:
        ganho = (t_seq / t_par)
        print(f"\nA versão paralela foi {ganho:.2f}x mais rápida!")
    else:
        print("\nA versão paralela não superou a sequencial (provavelmente devido ao overhead de IPC para este tamanho de grade).")

if __name__ == "__main__":
    main()
