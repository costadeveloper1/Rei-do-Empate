import csv
import os
from collections import defaultdict
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import PatternFill
import re

INPUT = 'dados_jogos_brutos/Principais.csv'
OUTPUT_DIR = 'dados_jogos_brutos'

GREEN_FILL = PatternFill(start_color='90EE90', end_color='90EE90', fill_type='solid')
RED_FILL = PatternFill(start_color='FFB6C1', end_color='FFB6C1', fill_type='solid')  # Rosa claro para alertas

def normalizar_nome(nome):
    return nome.replace(' ', '_').replace('/', '_')

def extrair_ano(season_name):
    # Tenta extrair o ano do início do nome da temporada (ex: '2024 MLS, Regular Season')
    match = re.match(r'(\d{4})', season_name)
    if match:
        return match.group(1)
    # Se não encontrar, retorna a própria string
    return season_name

def extrair_liga_principal(league_name):
    # Remove datas e subtipos, pega só o nome principal da liga
    partes = league_name.split(',')[0].split()
    if partes and partes[0].isdigit():
        return ' '.join(partes[1:]).strip()
    return league_name.strip()

def ler_jogos():
    jogos = []
    with open(INPUT, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                home = int(row['homeTeamScore'])
                away = int(row['awayTeamScore'])
                row['is_empate'] = str(home == away)
            except Exception:
                row['is_empate'] = 'False'
            jogos.append(row)
    return jogos

def agrupar_por_liga_ano(jogos):
    grupos = defaultdict(list)
    for row in jogos:
        liga_principal = extrair_liga_principal(row['League'])
        ano = extrair_ano(row['Season'])
        grupos[(liga_principal, ano)].append(row)
    return grupos

def analisar_time(jogos_time):
    # Só analisa jogos disputados
    jogos_disputados = [j for j in jogos_time if j['Status'] == 'Disputado']
    
    jogos_disputados.sort(key=lambda x: x['Date'])
    seq_sem_empate = []
    seq_empate = []
    atual_sem_empate = 0
    atual_empate = 0
    total_empates = 0
    for row in jogos_disputados:
        empate = row['is_empate'] == 'True'
        if empate:
            total_empates += 1
            atual_empate += 1
            if atual_sem_empate > 0:
                seq_sem_empate.append(atual_sem_empate)
                atual_sem_empate = 0
        else:
            atual_sem_empate += 1
            if atual_empate > 0:
                seq_empate.append(atual_empate)
                atual_empate = 0
    if atual_sem_empate > 0:
        seq_sem_empate.append(atual_sem_empate)
    if atual_empate > 0:
        seq_empate.append(atual_empate)
    maior_seq_sem_empate = max(seq_sem_empate) if seq_sem_empate else 0
    menor_seq_sem_empate = min(seq_sem_empate) if seq_sem_empate else 0
    maior_seq_empate = max(seq_empate) if seq_empate else 0
    menor_seq_empate = min(seq_empate) if seq_empate else 0
    
    # Calcular sequência atual (última sequência sem empate)
    sequencia_atual = atual_sem_empate if atual_sem_empate > 0 else 0
    
    return {
        'maior_seq_sem_empate': maior_seq_sem_empate,
        'menor_seq_sem_empate': menor_seq_sem_empate,
        'maior_seq_empate': maior_seq_empate,
        'menor_seq_empate': menor_seq_empate,
        'total_empates': total_empates,
        'sequencia_atual': sequencia_atual
    }

def encontrar_proximo_jogo(time, jogos_grupo):
    """Encontra o próximo jogo agendado para um time específico"""
    jogos_agendados = [j for j in jogos_grupo if j['Status'] == 'Agendado' and (j['Home'] == time or j['Away'] == time)]
    if not jogos_agendados:
        return None
    
    # Ordenar por data e pegar o primeiro
    jogos_agendados.sort(key=lambda x: x['Date'])
    return jogos_agendados[0]

def salvar_excel(ano, liga_principal, estatisticas, jogos_grupo):
    wb = Workbook()
    
    # Aba 1: Estatísticas (só jogos disputados)
    ws1 = wb.active
    ws1.title = "Estatísticas"
    campos = ['Time', 'Maior sequência sem empate', 'Menor sequência sem empate', 'Maior sequência de empates', 'Menor sequência de empates', 'Total de empates', 'Sequência Atual']
    ws1.append(campos)
    for row in estatisticas:
        ws1.append([
            row['Time'],
            row['Maior sequência sem empate'],
            row['Menor sequência sem empate'],
            row['Maior sequência de empates'],
            row['Menor sequência de empates'],
            row['Total de empates'],
            row['Sequência Atual']
        ])
    
    # Aba 2: Sequência de Jogos (só jogos disputados)
    ws2 = wb.create_sheet(title="Sequência de Jogos")
    campos_seq = ['Time', 'Data', 'Liga', 'Temporada', 'Tipo de Temporada', 'Mandante', 'Visitante', 'Placar', 'is_empate']
    ws2.append(campos_seq)
    
    # Organizar jogos disputados por time e data
    jogos_disputados = [j for j in jogos_grupo if j['Status'] == 'Disputado']
    jogos_por_time = defaultdict(list)
    for row in jogos_disputados:
        jogos_por_time[row['Home']].append(row)
        jogos_por_time[row['Away']].append(row)
    
    registros_unicos = set()
    for time in sorted(jogos_por_time.keys()):
        jogos_time = [j for j in jogos_disputados if j['Home'] == time or j['Away'] == time]
        jogos_time.sort(key=lambda x: x['Date'])
        for row in jogos_time:
            chave = (time, row['Date'], row['Home'], row['Away'], row['Season'])
            if chave in registros_unicos:
                continue
            registros_unicos.add(chave)
            placar = f"{row['homeTeamScore']} x {row['awayTeamScore']}"
            # Tipo de temporada: pega o que vier depois da vírgula em Season, se houver
            tipo_temporada = ''
            if ',' in row['Season']:
                tipo_temporada = row['Season'].split(',', 1)[1].strip()
            linha = [
                time,
                row['Date'],
                row['League'],
                row['Season'],
                tipo_temporada,
                row['Home'],
                row['Away'],
                placar,
                row['is_empate']
            ]
            ws2.append(linha)
            if row['is_empate'] == 'True':
                for col in range(1, len(campos_seq)+1):
                    ws2.cell(row=ws2.max_row, column=col).fill = GREEN_FILL
    
    # Aba 3: Próximos Jogos (jogos agendados)
    ws3 = wb.create_sheet(title="Próximos Jogos")
    campos_proximos = ['Data', 'Hora', 'Liga', 'Temporada', 'Tipo de Temporada', 'Mandante', 'Visitante']
    ws3.append(campos_proximos)
    
    # Organizar jogos agendados por data
    jogos_agendados = [j for j in jogos_grupo if j['Status'] == 'Agendado']
    jogos_agendados.sort(key=lambda x: x['Date'])
    
    for row in jogos_agendados:
        # Tipo de temporada: pega o que vier depois da vírgula em Season, se houver
        tipo_temporada = ''
        if ',' in row['Season']:
            tipo_temporada = row['Season'].split(',', 1)[1].strip()
        
        linha = [
            row['Date'],
            row['Time'],
            row['League'],
            row['Season'],
            tipo_temporada,
            row['Home'],
            row['Away']
        ]
        ws3.append(linha)
    
    # Aba 4: Alertas (times com 5+ jogos sem empate)
    ws4 = wb.create_sheet(title="Alertas")
    campos_alertas = ['Campeonato', 'Time', 'Sequência Atual', 'Próximo Jogo', 'Data', 'Hora', 'Adversário']
    ws4.append(campos_alertas)
    
    # Identificar times em alerta (5+ jogos sem empate)
    alertas = []
    for row in estatisticas:
        if row['Sequência Atual'] >= 5:  # Alerta para 5+ jogos sem empate
            time = row['Time']
            proximo_jogo = encontrar_proximo_jogo(time, jogos_grupo)
            
            if proximo_jogo:
                # Determinar adversário
                if proximo_jogo['Home'] == time:
                    adversario = proximo_jogo['Away']
                    local = "Casa"
                else:
                    adversario = proximo_jogo['Home']
                    local = "Fora"
                
                alerta = [
                    liga_principal,
                    time,
                    row['Sequência Atual'],
                    f"{local} vs {adversario}",
                    proximo_jogo['Date'],
                    proximo_jogo['Time'],
                    adversario
                ]
                alertas.append(alerta)
    
    # Adicionar alertas à aba
    for alerta in alertas:
        ws4.append(alerta)
        # Destacar linha em rosa se sequência >= 5
        if alerta[2] >= 5:
            for col in range(1, len(campos_alertas)+1):
                ws4.cell(row=ws4.max_row, column=col).fill = RED_FILL
    
    liga_puro = normalizar_nome(liga_principal)
    ano_puro = normalizar_nome(ano)
    output_file = f'{OUTPUT_DIR}/{ano_puro}_{liga_puro}.xlsx'
    wb.save(output_file)
    print(f'Relatório gerado: {output_file}')
    print(f'  - Jogos disputados: {len(jogos_disputados)}')
    print(f'  - Jogos agendados: {len(jogos_agendados)}')
    print(f'  - Times em alerta: {len(alertas)}')

def processar():
    print("Iniciando análise de empates...")
    print("Separando jogos disputados e agendados...")
    print("Identificando times em alerta (5+ jogos sem empate)...")
    
    jogos = ler_jogos()
    grupos = agrupar_por_liga_ano(jogos)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    for (liga_principal, ano), jogos_grupo in grupos.items():
        print(f"\nProcessando {liga_principal} - {ano}")
        
        times = set()
        for row in jogos_grupo:
            times.add(row['Home'])
            times.add(row['Away'])
        
        estatisticas = []
        for time in sorted(times):
            jogos_time = [j for j in jogos_grupo if j['Home'] == time or j['Away'] == time]
            stats = analisar_time(jogos_time)
            estatisticas.append({
                'Time': time,
                'Maior sequência sem empate': stats['maior_seq_sem_empate'],
                'Menor sequência sem empate': stats['menor_seq_sem_empate'],
                'Maior sequência de empates': stats['maior_seq_empate'],
                'Menor sequência de empates': stats['menor_seq_empate'],
                'Total de empates': stats['total_empates'],
                'Sequência Atual': stats['sequencia_atual']
            })
        
        salvar_excel(ano, liga_principal, estatisticas, jogos_grupo)
    
    print("\nProcessamento concluído!")

if __name__ == '__main__':
    processar()
