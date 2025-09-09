    #!/usr/bin/env python3
"""
🏭 Script Principal de Processamento de Jogos 2025
==================================================

Este script executa automaticamente toda a linha de produção:
1. Cruzamento de fixtures (Kaggle → dados_jogos_brutos)
2. Filtragem de jogos 2025 (dados_jogos_brutos + Ligas_extras → dados_jogos_2025_filtrados)
3. Junção final (dados_jogos_2025_filtrados → public/todos_jogos_2025.csv)

Uso: python executar_processamento.py
"""

import os
import sys
import subprocess
import time
from datetime import datetime

def executar_script(nome_script, descricao):
    """Executa um script Python e retorna o resultado"""
    print(f"\n{'='*60}")
    print(f"INICIANDO: {descricao}")
    print(f"Executando: {nome_script}")
    print(f"Inicio: {datetime.now().strftime('%H:%M:%S')}")
    print(f"{'='*60}")
    
    try:
        # Executa o script
        resultado = subprocess.run(
            [sys.executable, nome_script],
            capture_output=True,
            text=True,
            cwd=os.path.dirname(os.path.abspath(__file__))
        )
        
        # Exibe a saída
        if resultado.stdout:
            print(resultado.stdout)
        if resultado.stderr:
            print("Avisos/Erros:")
            print(resultado.stderr)
        
        # Verifica se foi bem-sucedido
        if resultado.returncode == 0:
            print(f"{descricao} - CONCLUIDO COM SUCESSO!")
            return True
        else:
            print(f"{descricao} - FALHOU!")
            print(f"Codigo de erro: {resultado.returncode}")
            return False
            
    except Exception as e:
        print(f"Erro ao executar {nome_script}: {e}")
        return False

def verificar_arquivos_necessarios():
    """Verifica se os arquivos necessários existem"""
    print("Verificando arquivos necessarios...")
    
    arquivos_necessarios = [
        "../jogos_kaggle/teams.csv",
        "../jogos_kaggle/leagues.csv", 
        "../jogos_kaggle/fixtures.csv"
    ]
    
    arquivos_faltando = []
    for arquivo in arquivos_necessarios:
        if not os.path.exists(arquivo):
            arquivos_faltando.append(arquivo)
        else:
            print(f"  - {arquivo}")
    
    if arquivos_faltando:
        print("\nArquivos necessarios nao encontrados:")
        for arquivo in arquivos_faltando:
            print(f"  - {arquivo}")
        print("\nCertifique-se de que os arquivos do Kaggle estao na pasta 'jogos_kaggle'")
        return False
    
    print("Todos os arquivos necessarios encontrados!")
    return True

def main():
    """Função principal que executa toda a linha de produção"""
    print("SISTEMA DE PROCESSAMENTO DE JOGOS 2025")
    print("=" * 50)
    print(f"Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Diretorio: {os.getcwd()}")
    
    # Verifica arquivos necessários
    if not verificar_arquivos_necessarios():
        print("\nProcessamento interrompido devido a arquivos faltando.")
        return
    
    # Lista de scripts para executar
    scripts = [
        ("01_cruzar_fixtures.py", "Cruzamento de Fixtures (Kaggle → dados_jogos_brutos)"),
        ("02_filtrar_jogos_2025.py", "Filtragem de Jogos 2025 (dados_jogos_brutos + Ligas_extras → dados_jogos_2025_filtrados)"),
        ("03_juntar_jogos_2025.py", "Junção Final (dados_jogos_2025_filtrados → public/todos_jogos_2025.csv)")
    ]
    
    # Executa cada script
    sucessos = 0
    falhas = 0
    
    for script, descricao in scripts:
        if executar_script(script, descricao):
            sucessos += 1
        else:
            falhas += 1
            print(f"\nProcessamento interrompido na etapa: {descricao}")
            break
        
        # Pequena pausa entre scripts
        time.sleep(1)
    
    # Resumo final
    print(f"\n{'='*60}")
    print("RESUMO FINAL DO PROCESSAMENTO")
    print(f"{'='*60}")
    print(f"Scripts executados com sucesso: {sucessos}")
    print(f"Scripts que falharam: {falhas}")
    print(f"Fim: {datetime.now().strftime('%H:%M:%S')}")
    
    if falhas == 0:
        print("\nTODOS OS PROCESSOS FORAM CONCLUIDOS COM SUCESSO!")
        print("Arquivo final gerado: public/todos_jogos_2025.csv")
        print("O site agora tem os dados mais recentes!")
    else:
        print(f"\nProcessamento incompleto. {falhas} etapa(s) falharam.")
        print("Verifique os erros acima e tente novamente.")

if __name__ == "__main__":
    main() 