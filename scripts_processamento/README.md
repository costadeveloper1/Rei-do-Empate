# 🏭 Sistema de Processamento de Jogos 2025

Este diretório contém todos os scripts necessários para processar os dados de jogos de 2025, desde os dados brutos do Kaggle até o arquivo final usado pelo site.

## 📁 Estrutura dos Scripts

```
scripts_processamento/
├── 01_cruzar_fixtures.py      # Converte dados Kaggle → dados_jogos_brutos
├── 02_filtrar_jogos_2025.py   # Filtra jogos 2025 + converte fuso horário
├── 03_juntar_jogos_2025.py    # Junta todos os jogos em um arquivo final
├── executar_processamento.py  # 🚀 SCRIPT PRINCIPAL - executa tudo automaticamente
└── README.md                  # Este arquivo
```

## 🚀 Como Usar

### Opção 1: Execução Automática (Recomendado)
```bash
cd scripts_processamento
python executar_processamento.py
```

### Opção 2: Execução Manual (Script por Script)
```bash
cd scripts_processamento

# 1. Cruzar fixtures
python 01_cruzar_fixtures.py

# 2. Filtrar jogos 2025
python 02_filtrar_jogos_2025.py

# 3. Juntar tudo
python 03_juntar_jogos_2025.py
```

## 📊 Fluxo de Processamento

### 1. **Cruzamento de Fixtures** (`01_cruzar_fixtures.py`)
- **Entrada:** `../jogos_kaggle/fixtures.csv`, `teams.csv`, `leagues.csv`
- **Saída:** `../dados_jogos_brutos/` (um arquivo por liga)
- **Função:** Converte dados do Kaggle para formato padronizado

### 2. **Filtragem de Jogos 2025** (`02_filtrar_jogos_2025.py`)
- **Entrada:** `../dados_jogos_brutos/` + `../Ligas_extras/`
- **Saída:** `../dados_jogos_2025_filtrados/`
- **Funções:**
  - Filtra apenas jogos de 2025
  - Converte fuso horário UTC → Brasília
  - Traduz nomes de ligas
  - Padroniza formato de dados

### 3. **Junção Final** (`03_juntar_jogos_2025.py`)
- **Entrada:** `../dados_jogos_2025_filtrados/`
- **Saída:** `../public/todos_jogos_2025.csv`
- **Função:** Junta todos os jogos em um único arquivo para o site

## ⚙️ Requisitos

### Arquivos Necessários
Antes de executar, certifique-se de que existem:
- `../jogos_kaggle/teams.csv`
- `../jogos_kaggle/leagues.csv`
- `../jogos_kaggle/fixtures.csv`

### Dependências Python
```bash
pip install pandas pytz
```

## 🕐 Fuso Horário

O sistema converte automaticamente os horários de **UTC (GMT 0)** para **Brasília**:
- **Antes:** 20:00 UTC
- **Depois:** 17:00 Brasília (UTC-3)

## 📈 Resultado Final

Após a execução completa, você terá:
- ✅ `public/todos_jogos_2025.csv` - Arquivo final com todos os jogos de 2025
- ✅ Horários convertidos para Brasília
- ✅ Nomes de ligas traduzidos
- ✅ Dados padronizados e limpos

## 🔧 Solução de Problemas

### Erro: "Arquivos necessários não encontrados"
- Verifique se os arquivos do Kaggle estão na pasta `jogos_kaggle/`
- Baixe os arquivos do Kaggle se necessário

### Erro: "ModuleNotFoundError: No module named 'pandas'"
```bash
pip install pandas pytz
```

### Erro: "Permission denied"
- No Windows: Execute o PowerShell como administrador
- No Linux/Mac: Use `chmod +x executar_processamento.py`

## 📝 Logs e Feedback

O script principal fornece feedback detalhado:
- ✅ Progresso de cada etapa
- 📊 Número de arquivos processados
- ⚠️ Avisos e erros
- 🎉 Confirmação de sucesso

## 🔄 Atualizações

Para atualizar os dados:
1. Substitua os arquivos em `jogos_kaggle/` pelos mais recentes
2. Execute `python executar_processamento.py`
3. O site automaticamente usará os novos dados 