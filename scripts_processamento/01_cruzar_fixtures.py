import csv
from datetime import datetime
import os

# Lista de ligas desejadas para processar (apenas nomes, sem datas)
LIGAS_DESEJADAS = [
    "English Premier League",
    "LALIGA",
    "Italian Serie A",
    "German Bundesliga",
    "Ligue 1",
    "English League Championship",
    "Spanish LALIGA 2",
    'LALIGA',
    "Italian Serie B",
    "German 2. Bundesliga",
    "Ligue 2",
    "Belgian Pro League",
    "Challenger Pro League",
    "Brazilian Serie A",
    "Brazilian Serie B",
    "Argentine Liga Profesional de Fútbol",
    
]

# Arquivos auxiliares (caminhos ajustados para pasta raiz)
TEAMS = 'jogos_kaggle/teams.csv'
LEAGUES = 'jogos_kaggle/leagues.csv'
FIXTURES = 'jogos_kaggle/fixtures.csv'

def carregar_dict_csv(arquivo, chave, valor):
    d = {}
    with open(arquivo, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            d[row[chave]] = row[valor]
    return d

def obter_temporadas_nomeadas():
    # Retorna dict: {seasonType: seasonName}
    temporadas = {}
    with open(LEAGUES, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            st = row.get('seasonType')
            sn = row.get('seasonName')
            if st and sn:
                temporadas[st] = sn
    return temporadas

def extrair_nome_liga(league_name):
    # Remove ano/temporada do início do nome da liga, se houver
    partes = league_name.split(' ', 1)
    if len(partes) == 2 and any(char.isdigit() for char in partes[0]):
        return partes[1].strip()
    return league_name.strip()

def determinar_status_jogo(row):
    """
    Determina o status do jogo baseado no statusId.
    Retorna 'Disputado' se o jogo aconteceu, 'Agendado' caso contrário.
    """
    if 'statusId' in row:
        if row['statusId'] == '1':
            return 'Agendado'
        else:
            return 'Disputado'
    return 'Desconhecido'

def main():
    print("Iniciando cruzamento de fixtures...")
    print("Incluindo jogos disputados e agendados das ligas desejadas...")

    # Carregar dicionários auxiliares
    teams = carregar_dict_csv(TEAMS, 'teamId', 'name')
    leagues = carregar_dict_csv(LEAGUES, 'leagueId', 'leagueName')
    temporadas_nomeadas = obter_temporadas_nomeadas()

    # Organizar jogos por temporada e liga
    jogos = []
    campos = ['League', 'Season', 'Date', 'Time', 'Home', 'Away', 'homeTeamWinner', 'awayTeamWinner', 'homeTeamScore', 'awayTeamScore', 'Status']

    try:
        with open(FIXTURES, encoding='utf-8') as fin:
            reader = csv.DictReader(fin)
            for row in reader:
                temporada = row.get('seasonType')
                nome_temporada = temporadas_nomeadas.get(temporada, temporada)
                data_jogo = row['date']
                try:
                    dt = datetime.strptime(data_jogo, '%Y-%m-%d %H:%M:%S')
                    data = dt.strftime('%Y-%m-%d')
                    hora = dt.strftime('%H:%M')
                except Exception:
                    data = data_jogo
                    hora = ''
                home = teams.get(row['homeTeamId'], row['homeTeamId'])
                away = teams.get(row['awayTeamId'], row['awayTeamId'])
                league = leagues.get(row['leagueId'], row['leagueId'])
                nome_liga_puro = extrair_nome_liga(league)
                # Só processa se o nome puro da liga estiver na lista desejada
                if nome_liga_puro not in LIGAS_DESEJADAS:
                    continue
                
                # Determinar status do jogo
                status = determinar_status_jogo(row)
                
                jogo = {
                    'League': league,
                    'Season': nome_temporada,
                    'Date': data,
                    'Time': hora,
                    'Home': home,
                    'Away': away,
                    'homeTeamWinner': row.get('homeTeamWinner', ''),
                    'awayTeamWinner': row.get('awayTeamWinner', ''),
                    'homeTeamScore': row.get('homeTeamScore', ''),
                    'awayTeamScore': row.get('awayTeamScore', ''),
                    'Status': status
                }
                jogos.append(jogo)

        print(f"Total de jogos encontrados: {len(jogos)}")
        
        # Contar por status
        disputados = sum(1 for j in jogos if j['Status'] == 'Disputado')
        agendados = sum(1 for j in jogos if j['Status'] == 'Agendado')
        print(f"Jogos disputados: {disputados}")
        print(f"Jogos agendados: {agendados}")

        # Ordenar por nome da liga e depois temporada
        jogos.sort(key=lambda x: (extrair_nome_liga(x['League']), x['Season']))

        # Criar pasta de saída se não existir
        output_dir = 'dados_jogos_brutos'
        os.makedirs(output_dir, exist_ok=True)
        OUTPUT = f'{output_dir}/Principais.csv'
        with open(OUTPUT, 'w', newline='', encoding='utf-8') as fout:
            writer = csv.DictWriter(fout, fieldnames=campos)
            writer.writeheader()
            for jogo in jogos:
                writer.writerow(jogo)
        print(f'Arquivo {OUTPUT} gerado com sucesso! Total de jogos: {len(jogos)}')

    except FileNotFoundError:
        print(f'Arquivo {FIXTURES} nao encontrado. Verifique se o arquivo esta presente.')

if __name__ == '__main__':
    main() 