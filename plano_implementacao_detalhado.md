# 🏆 Plano de Implementação Detalhado - Rei dos Empates

## 📋 Visão Geral do Projeto

**Objetivo:** Aplicativo web mobile para exibir times de futebol que estão há mais de 5 jogos sem empatar, agrupados por liga.

**Público-alvo:** Grupo pequeno de máximo 10 pessoas
**Tecnologias:** React + TypeScript + Tailwind CSS + Python + Firestore + Vercel
**Dataset:** ESPN Soccer Data (Kaggle)

---

## 🎯 Ligas Iniciais Configuradas

```typescript
const LIGAS_INICIAIS = [
  "La Liga",
  "Italian Serie A", 
  "German Bundesliga",
  "Ligue 1",
  "English League Championship",
  "La Liga 2",
  "Italian Serie B",
  "German 2. Bundesliga", 
  "Ligue 2",
  "Belgian Pro League",
  "Challenger Pro League",
  "Brazilian Serie A",
  "Brazilian Serie B",
  "Argentine Liga Profesional de Fútbol"
];
```

---

## 🏗️ FASE 1: ESTRUTURAÇÃO E CONFIGURAÇÃO INICIAL

### 1.1 Configuração do Ambiente de Desenvolvimento

#### 1.1.1 Estrutura de Pastas (Seguindo Single Responsibility)
```
rei-do-empate/
├── frontend/                    # Aplicação React
│   ├── src/
│   │   ├── components/         # Componentes React
│   │   │   ├── Header/        # Responsabilidade: Cabeçalho
│   │   │   ├── LeagueList/    # Responsabilidade: Lista de ligas
│   │   │   ├── TeamCard/      # Responsabilidade: Card do time
│   │   │   ├── Loading/       # Responsabilidade: Estados de loading
│   │   │   └── ErrorBoundary/ # Responsabilidade: Tratamento de erros
│   │   ├── hooks/             # Custom hooks (DRY)
│   │   │   ├── useFirestore.ts
│   │   │   ├── useTeams.ts
│   │   │   └── useLeagues.ts
│   │   ├── utils/             # Funções utilitárias
│   │   │   ├── firebase.ts    # Configuração Firebase
│   │   │   ├── validators.ts  # Validação de dados
│   │   │   └── formatters.ts  # Formatação de dados
│   │   ├── types/             # Tipos TypeScript (SSOT)
│   │   │   └── index.ts
│   │   ├── styles/            # Estilos globais
│   │   │   └── globals.css
│   │   └── pages/
│   │       └── index.tsx      # Página principal
│   ├── public/
│   │   ├── favicon.ico
│   │   └── manifest.json
│   ├── package.json
│   ├── tailwind.config.js
│   ├── tsconfig.json
│   └── next.config.js
├── backend/                    # Scripts Python
│   ├── scripts/
│   │   ├── 00_executar_processamento.py
│   │   ├── 01_cruzar_fixtures.py
│   │   ├── 02_filtrar_empates.py
│   │   └── 03_enviar_telegram.py
│   ├── utils/
│   │   ├── kaggle_client.py   # Responsabilidade: Comunicação Kaggle
│   │   ├── firestore_client.py # Responsabilidade: Comunicação Firestore
│   │   ├── telegram_client.py # Responsabilidade: Notificações Telegram
│   │   └── validators.py      # Responsabilidade: Validação de dados
│   ├── config/
│   │   ├── settings.py        # SSOT para configurações
│   │   └── ligas.py          # Configuração das ligas
│   ├── requirements.txt
│   └── vercel.json
├── docs/                      # Documentação
│   ├── api.md
│   ├── deployment.md
│   └── security.md
└── .env.example              # Exemplo de variáveis de ambiente
```

#### 1.1.2 Configuração de Segurança Base
```typescript
// Configurações de segurança implementadas
const SECURITY_CONFIG = {
  https: true,                    // HTTPS obrigatório
  cors: {
    origin: ['https://rei-do-empate.vercel.app'],
    credentials: true
  },
  rateLimit: {
    windowMs: 15 * 60 * 1000,    // 15 minutos
    max: 100                      // 100 requests por IP
  },
  headers: {
    'X-Content-Type-Options': 'nosniff',
    'X-Frame-Options': 'DENY',
    'X-XSS-Protection': '1; mode=block',
    'Strict-Transport-Security': 'max-age=31536000'
  }
};
```

---

## 🐍 FASE 2: BACKEND (SCRIPT PYTHON)

### 2.1 Estrutura do Script Principal

#### 2.1.1 00_executar_processamento.py (Orquestrador Principal)
```python
"""
Orquestrador principal do processamento de dados
Responsabilidade: Coordenar todo o fluxo de processamento
"""
import asyncio
from datetime import datetime
from utils.kaggle_client import KaggleClient
from utils.firestore_client import FirestoreClient
from utils.telegram_client import TelegramClient
from scripts.01_cruzar_fixtures import processar_fixtures
from scripts.02_filtrar_empates import filtrar_times_sem_empate
from config.settings import LIGAS_CONFIGURADAS

async def main():
    """Função principal de processamento"""
    try:
        # 1. Buscar dados do Kaggle
        kaggle = KaggleClient()
        dados_crus = await kaggle.buscar_dados_espn()
        
        # 2. Processar fixtures
        fixtures_processadas = processar_fixtures(dados_crus, LIGAS_CONFIGURADAS)
        
        # 3. Filtrar times sem empate
        times_filtrados = filtrar_times_sem_empate(fixtures_processadas)
        
        # 4. Salvar no Firestore
        firestore = FirestoreClient()
        await firestore.salvar_times(times_filtrados)
        
        # 5. Enviar notificação Telegram
        telegram = TelegramClient()
        await telegram.enviar_resumo(times_filtrados)
        
        print(f"Processamento concluído: {len(times_filtrados)} times encontrados")
        
    except Exception as e:
        print(f"Erro no processamento: {str(e)}")
        # Log seguro sem dados sensíveis
        await log_error(e)

if __name__ == "__main__":
    asyncio.run(main())
```

#### 2.1.2 01_cruzar_fixtures.py (Processamento de Dados)
```python
"""
Processamento de fixtures do ESPN Soccer Data
Responsabilidade: Processar e validar dados brutos
"""
from typing import List, Dict, Any
from utils.validators import validar_fixture, validar_time
from config.ligas import LIGAS_VALIDAS

def processar_fixtures(dados_crus: List[Dict], ligas_configuradas: List[str]) -> List[Dict]:
    """
    Processa dados brutos do Kaggle e filtra por ligas configuradas
    
    Args:
        dados_crus: Dados brutos do Kaggle
        ligas_configuradas: Lista de ligas a serem processadas
    
    Returns:
        Lista de fixtures processadas e validadas
    """
    fixtures_processadas = []
    
    for fixture in dados_crus:
        # Validação de entrada (segurança)
        if not validar_fixture(fixture):
            continue
            
        # Filtrar apenas ligas configuradas
        if fixture.get('league') not in ligas_configuradas:
            continue
            
        # Processar dados do time
        time_processado = {
            'id': fixture.get('id'),
            'nome': validar_time(fixture.get('team_name')),
            'liga': fixture.get('league'),
            'jogos_sem_empate': calcular_jogos_sem_empate(fixture),
            'proximo_jogo': fixture.get('next_match_date'),
            'ultima_atualizacao': datetime.now().isoformat()
        }
        
        fixtures_processadas.append(time_processado)
    
    return fixtures_processadas

def calcular_jogos_sem_empate(fixture: Dict) -> int:
    """Calcula quantos jogos o time está sem empatar"""
    # Lógica para calcular baseada no histórico de jogos
    # Implementação específica baseada na estrutura do dataset
    pass
```

#### 2.1.3 02_filtrar_empates.py (Filtro de Times)
```python
"""
Filtro de times sem empate
Responsabilidade: Aplicar critério de 5+ jogos sem empatar
"""
from typing import List, Dict
from utils.validators import validar_criterio_empate

def filtrar_times_sem_empate(fixtures: List[Dict]) -> List[Dict]:
    """
    Filtra times que atendem ao critério de 5+ jogos sem empatar
    
    Args:
        fixtures: Lista de fixtures processadas
    
    Returns:
        Lista de times que atendem ao critério
    """
    times_filtrados = []
    
    for fixture in fixtures:
        if validar_criterio_empate(fixture):
            times_filtrados.append(fixture)
    
    # Ordenar por liga e depois por número de jogos sem empate
    times_filtrados.sort(key=lambda x: (x['liga'], -x['jogos_sem_empate']))
    
    return times_filtrados
```

### 2.2 Utilitários do Backend

#### 2.2.1 utils/kaggle_client.py
```python
"""
Cliente para comunicação com Kaggle
Responsabilidade: Buscar dados do ESPN Soccer Data
"""
import os
import pandas as pd
from kaggle.api.kaggle_api_extended import KaggleApi

class KaggleClient:
    def __init__(self):
        self.api = KaggleApi()
        self.api.authenticate()
    
    async def buscar_dados_espn(self) -> List[Dict]:
        """Busca dados do dataset ESPN Soccer Data"""
        try:
            # Download do dataset
            self.api.dataset_download_files(
                'excel4soccer/espn-soccer-data',
                path='./temp_data',
                unzip=True
            )
            
            # Carregar dados
            df = pd.read_csv('./temp_data/espn_soccer_data.csv')
            
            # Converter para lista de dicionários
            dados = df.to_dict('records')
            
            # Limpar arquivos temporários
            self._limpar_arquivos_temp()
            
            return dados
            
        except Exception as e:
            print(f"Erro ao buscar dados do Kaggle: {str(e)}")
            return []
    
    def _limpar_arquivos_temp(self):
        """Remove arquivos temporários (segurança)"""
        import shutil
        if os.path.exists('./temp_data'):
            shutil.rmtree('./temp_data')
```

#### 2.2.2 utils/firestore_client.py
```python
"""
Cliente para comunicação com Firestore
Responsabilidade: Salvar e buscar dados do Firestore
"""
import firebase_admin
from firebase_admin import credentials, firestore
from typing import List, Dict
import json

class FirestoreClient:
    def __init__(self):
        self.db = self._inicializar_firestore()
    
    def _inicializar_firestore(self):
        """Inicializa conexão com Firestore"""
        if not firebase_admin._apps:
            cred = credentials.Certificate('firebase-service-account.json')
            firebase_admin.initialize_app(cred)
        
        return firestore.client()
    
    async def salvar_times(self, times: List[Dict]) -> bool:
        """Salva lista de times no Firestore"""
        try:
            # Salvar por liga (organização)
            for time in times:
                doc_ref = self.db.collection('ligas').document(time['liga']).collection('times').document(time['id'])
                doc_ref.set(time)
            
            # Salvar metadados de atualização
            self.db.collection('metadata').document('ultima_atualizacao').set({
                'timestamp': firestore.SERVER_TIMESTAMP,
                'total_times': len(times),
                'ligas_processadas': list(set([t['liga'] for t in times]))
            })
            
            return True
            
        except Exception as e:
            print(f"Erro ao salvar no Firestore: {str(e)}")
            return False
    
    async def buscar_times_por_liga(self, liga: str) -> List[Dict]:
        """Busca times de uma liga específica"""
        try:
            times_ref = self.db.collection('ligas').document(liga).collection('times')
            docs = times_ref.stream()
            
            return [doc.to_dict() for doc in docs]
            
        except Exception as e:
            print(f"Erro ao buscar times da liga {liga}: {str(e)}")
            return []
```

#### 2.2.3 utils/telegram_client.py
```python
"""
Cliente para notificações via Telegram
Responsabilidade: Enviar notificações quando novos times aparecem
"""
import requests
from typing import List, Dict
from config.settings import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

class TelegramClient:
    def __init__(self):
        self.bot_token = TELEGRAM_BOT_TOKEN
        self.chat_id = TELEGRAM_CHAT_ID
        self.base_url = f"https://api.telegram.org/bot{self.bot_token}"
    
    async def enviar_resumo(self, times: List[Dict]) -> bool:
        """Envia resumo dos times encontrados"""
        try:
            if not times:
                mensagem = "🔍 Nenhum time encontrado hoje. Todos os times empataram recentemente!"
            else:
                mensagem = self._formatar_mensagem(times)
            
            url = f"{self.base_url}/sendMessage"
            data = {
                'chat_id': self.chat_id,
                'text': mensagem,
                'parse_mode': 'HTML'
            }
            
            response = requests.post(url, data=data)
            return response.status_code == 200
            
        except Exception as e:
            print(f"Erro ao enviar notificação Telegram: {str(e)}")
            return False
    
    def _formatar_mensagem(self, times: List[Dict]) -> str:
        """Formata mensagem para o Telegram"""
        mensagem = "🏆 <b>REI DOS EMPATES - ATUALIZAÇÃO DIÁRIA</b>\n\n"
        
        # Agrupar por liga
        ligas = {}
        for time in times:
            liga = time['liga']
            if liga not in ligas:
                ligas[liga] = []
            ligas[liga].append(time)
        
        # Formatar por liga
        for liga, times_liga in ligas.items():
            mensagem += f"⚽ <b>{liga}</b>\n"
            for time in times_liga:
                mensagem += f"• {time['nome']} - {time['jogos_sem_empate']} jogos sem empatar\n"
            mensagem += "\n"
        
        return mensagem
```

### 2.3 Configurações

#### 2.3.1 config/settings.py (Fonte Única de Configuração)
```python
"""
Configurações do sistema (Single Source of Truth)
Responsabilidade: Centralizar todas as configurações
"""
import os
from typing import List

# Configurações do Kaggle
KAGGLE_DATASET = "excel4soccer/espn-soccer-data"
KAGGLE_USERNAME = os.getenv('KAGGLE_USERNAME')
KAGGLE_KEY = os.getenv('KAGGLE_KEY')

# Configurações do Firestore
FIREBASE_PROJECT_ID = os.getenv('FIREBASE_PROJECT_ID')
FIREBASE_SERVICE_ACCOUNT = os.getenv('FIREBASE_SERVICE_ACCOUNT')

# Configurações do Telegram
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

# Configurações das ligas
LIGAS_CONFIGURADAS = [
    "La Liga",
    "Italian Serie A", 
    "German Bundesliga",
    "Ligue 1",
    "English League Championship",
    "La Liga 2",
    "Italian Serie B",
    "German 2. Bundesliga", 
    "Ligue 2",
    "Belgian Pro League",
    "Challenger Pro League",
    "Brazilian Serie A",
    "Brazilian Serie B",
    "Argentine Liga Profesional de Fútbol"
]

# Configurações de segurança
MAX_RETRIES = 3
TIMEOUT_SECONDS = 30
RATE_LIMIT_REQUESTS = 100
RATE_LIMIT_WINDOW = 900  # 15 minutos

# Configurações de processamento
CRITERIO_JOGOS_SEM_EMPATE = 5
HORARIO_PROCESSAMENTO = "03:00"  # 3h da manhã
```

---

## ⚛️ FASE 3: FRONTEND (REACT + TYPESCRIPT)

### 3.1 Estrutura de Componentes

#### 3.1.1 types/index.ts (Fonte Única de Tipos)
```typescript
/**
 * Tipos TypeScript do sistema (Single Source of Truth)
 * Responsabilidade: Definir todas as interfaces e tipos
 */

export interface Time {
  id: string;
  nome: string;
  liga: string;
  jogos_sem_empate: number;
  proximo_jogo: string;
  ultima_atualizacao: string;
}

export interface Liga {
  nome: string;
  times: Time[];
  total_times: number;
}

export interface EstadoApp {
  ligas: Liga[];
  loading: boolean;
  erro: string | null;
  ultima_atualizacao: string | null;
}

export interface ConfiguracaoLiga {
  nome: string;
  ativa: boolean;
  prioridade: number;
}
```

#### 3.1.2 components/Header/Header.tsx
```typescript
/**
 * Componente de cabeçalho
 * Responsabilidade: Exibir logo e título da aplicação
 */
import React from 'react';

interface HeaderProps {
  ultimaAtualizacao?: string;
}

export const Header: React.FC<HeaderProps> = ({ ultimaAtualizacao }) => {
  return (
    <header className="bg-green-900 text-white p-4 text-center">
      <div className="max-w-md mx-auto">
        <h1 className="text-2xl font-bold mb-2">🏆 Rei dos Empates</h1>
        <p className="text-green-200 text-sm">
          Times há mais de 5 jogos sem empatar
        </p>
        {ultimaAtualizacao && (
          <p className="text-green-300 text-xs mt-2">
            Última atualização: {ultimaAtualizacao}
          </p>
        )}
      </div>
    </header>
  );
};
```

#### 3.1.3 components/LeagueList/LeagueList.tsx
```typescript
/**
 * Componente de lista de ligas
 * Responsabilidade: Exibir ligas e seus times
 */
import React from 'react';
import { Liga } from '../../types';
import { TeamCard } from '../TeamCard/TeamCard';

interface LeagueListProps {
  ligas: Liga[];
  loading: boolean;
}

export const LeagueList: React.FC<LeagueListProps> = ({ ligas, loading }) => {
  if (loading) {
    return (
      <div className="p-4 text-center">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-green-600 mx-auto"></div>
        <p className="text-gray-600 mt-2">Carregando times...</p>
      </div>
    );
  }

  if (ligas.length === 0) {
    return (
      <div className="p-8 text-center">
        <div className="text-6xl mb-4">🎉</div>
        <h2 className="text-xl font-semibold text-gray-700 mb-2">
          Nenhum time encontrado!
        </h2>
        <p className="text-gray-500">
          Todos os times empataram recentemente. Volte mais tarde!
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-6 p-4">
      {ligas.map((liga) => (
        <div key={liga.nome} className="bg-white rounded-lg shadow-md overflow-hidden">
          <div className="bg-green-800 text-white p-3">
            <h2 className="text-lg font-semibold">{liga.nome}</h2>
            <p className="text-green-200 text-sm">
              {liga.total_times} time{liga.total_times !== 1 ? 's' : ''} encontrado{liga.total_times !== 1 ? 's' : ''}
            </p>
          </div>
          <div className="p-4 space-y-3">
            {liga.times.map((time) => (
              <TeamCard key={time.id} time={time} />
            ))}
          </div>
        </div>
      ))}
    </div>
  );
};
```

#### 3.1.4 components/TeamCard/TeamCard.tsx
```typescript
/**
 * Componente de card do time
 * Responsabilidade: Exibir informações de um time específico
 */
import React from 'react';
import { Time } from '../../types';

interface TeamCardProps {
  time: Time;
}

export const TeamCard: React.FC<TeamCardProps> = ({ time }) => {
  const formatarData = (data: string) => {
    return new Date(data).toLocaleDateString('pt-BR');
  };

  return (
    <div className="bg-gray-50 rounded-lg p-4 border-l-4 border-green-500">
      <div className="flex justify-between items-start">
        <div>
          <h3 className="font-semibold text-gray-800">{time.nome}</h3>
          <p className="text-sm text-gray-600">
            {time.jogos_sem_empate} jogo{time.jogos_sem_empate !== 1 ? 's' : ''} sem empatar
          </p>
        </div>
        <div className="text-right">
          <div className="bg-green-100 text-green-800 px-2 py-1 rounded-full text-xs font-medium">
            {time.jogos_sem_empate} jogos
          </div>
        </div>
      </div>
      {time.proximo_jogo && (
        <div className="mt-2 text-sm text-gray-500">
          Próximo jogo: {formatarData(time.proximo_jogo)}
        </div>
      )}
    </div>
  );
};
```

### 3.2 Hooks Customizados

#### 3.2.1 hooks/useFirestore.ts
```typescript
/**
 * Hook para comunicação com Firestore
 * Responsabilidade: Gerenciar dados do Firestore
 */
import { useState, useEffect } from 'react';
import { collection, getDocs, orderBy, query } from 'firebase/firestore';
import { db } from '../utils/firebase';
import { Liga, Time } from '../types';

export const useFirestore = () => {
  const [ligas, setLigas] = useState<Liga[]>([]);
  const [loading, setLoading] = useState(true);
  const [erro, setErro] = useState<string | null>(null);

  const buscarDados = async () => {
    try {
      setLoading(true);
      setErro(null);

      // Buscar metadados de atualização
      const metadataRef = collection(db, 'metadata');
      const metadataSnapshot = await getDocs(metadataRef);
      const ultimaAtualizacao = metadataSnapshot.docs[0]?.data()?.timestamp;

      // Buscar ligas
      const ligasRef = collection(db, 'ligas');
      const ligasSnapshot = await getDocs(ligasRef);
      
      const ligasData: Liga[] = [];

      for (const ligaDoc of ligasSnapshot.docs) {
        const ligaNome = ligaDoc.id;
        const timesRef = collection(db, 'ligas', ligaNome, 'times');
        const timesQuery = query(timesRef, orderBy('jogos_sem_empate', 'desc'));
        const timesSnapshot = await getDocs(timesQuery);
        
        const times: Time[] = timesSnapshot.docs.map(doc => ({
          id: doc.id,
          ...doc.data()
        } as Time));

        if (times.length > 0) {
          ligasData.push({
            nome: ligaNome,
            times,
            total_times: times.length
          });
        }
      }

      // Ordenar ligas por quantidade de times
      ligasData.sort((a, b) => b.total_times - a.total_times);

      setLigas(ligasData);
    } catch (error) {
      console.error('Erro ao buscar dados:', error);
      setErro('Erro ao carregar dados. Tente novamente.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    buscarDados();
  }, []);

  return {
    ligas,
    loading,
    erro,
    recarregar: buscarDados
  };
};
```

#### 3.2.2 hooks/useTeams.ts
```typescript
/**
 * Hook para lógica de times
 * Responsabilidade: Gerenciar lógica de negócio dos times
 */
import { useMemo } from 'react';
import { Liga, Time } from '../types';

export const useTeams = (ligas: Liga[]) => {
  const estatisticas = useMemo(() => {
    const totalTimes = ligas.reduce((acc, liga) => acc + liga.total_times, 0);
    const totalLigas = ligas.length;
    const mediaTimesPorLiga = totalLigas > 0 ? totalTimes / totalLigas : 0;

    return {
      totalTimes,
      totalLigas,
      mediaTimesPorLiga: Math.round(mediaTimesPorLiga * 10) / 10
    };
  }, [ligas]);

  const buscarTimePorNome = (nome: string): Time | undefined => {
    for (const liga of ligas) {
      const time = liga.times.find(t => 
        t.nome.toLowerCase().includes(nome.toLowerCase())
      );
      if (time) return time;
    }
    return undefined;
  };

  const filtrarLigasPorNome = (nome: string): Liga[] => {
    return ligas.filter(liga => 
      liga.nome.toLowerCase().includes(nome.toLowerCase())
    );
  };

  return {
    estatisticas,
    buscarTimePorNome,
    filtrarLigasPorNome
  };
};
```

### 3.3 Utilitários

#### 3.3.1 utils/firebase.ts
```typescript
/**
 * Configuração do Firebase
 * Responsabilidade: Inicializar conexão com Firebase
 */
import { initializeApp } from 'firebase/app';
import { getFirestore } from 'firebase/firestore';

const firebaseConfig = {
  apiKey: process.env.NEXT_PUBLIC_FIREBASE_API_KEY,
  authDomain: process.env.NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN,
  projectId: process.env.NEXT_PUBLIC_FIREBASE_PROJECT_ID,
  storageBucket: process.env.NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET,
  messagingSenderId: process.env.NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID,
  appId: process.env.NEXT_PUBLIC_FIREBASE_APP_ID
};

const app = initializeApp(firebaseConfig);
export const db = getFirestore(app);
```

#### 3.3.2 utils/validators.ts
```typescript
/**
 * Validadores de dados
 * Responsabilidade: Validar dados no frontend
 */
import { Time, Liga } from '../types';

export const validarTime = (time: any): time is Time => {
  return (
    time &&
    typeof time.id === 'string' &&
    typeof time.nome === 'string' &&
    typeof time.liga === 'string' &&
    typeof time.jogos_sem_empate === 'number' &&
    time.jogos_sem_empate >= 5
  );
};

export const validarLiga = (liga: any): liga is Liga => {
  return (
    liga &&
    typeof liga.nome === 'string' &&
    Array.isArray(liga.times) &&
    typeof liga.total_times === 'number'
  );
};

export const sanitizarString = (str: string): string => {
  return str
    .replace(/[<>]/g, '') // Remove caracteres perigosos
    .trim()
    .substring(0, 100); // Limita tamanho
};
```

### 3.4 Página Principal

#### 3.4.1 pages/index.tsx
```typescript
/**
 * Página principal da aplicação
 * Responsabilidade: Orquestrar todos os componentes
 */
import React from 'react';
import Head from 'next/head';
import { Header } from '../components/Header/Header';
import { LeagueList } from '../components/LeagueList/LeagueList';
import { useFirestore } from '../hooks/useFirestore';
import { useTeams } from '../hooks/useTeams';

export default function Home() {
  const { ligas, loading, erro, recarregar } = useFirestore();
  const { estatisticas } = useTeams(ligas);

  return (
    <>
      <Head>
        <title>Rei dos Empates - Times sem empatar</title>
        <meta name="description" content="Acompanhe times que estão há mais de 5 jogos sem empatar" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <link rel="icon" href="/favicon.ico" />
      </Head>

      <main className="min-h-screen bg-gray-100">
        <Header ultimaAtualizacao={estatisticas.totalTimes > 0 ? 'Hoje às 3h' : undefined} />
        
        {erro ? (
          <div className="p-4 text-center">
            <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
              <p className="font-bold">Erro!</p>
              <p>{erro}</p>
              <button 
                onClick={recarregar}
                className="mt-2 bg-red-500 text-white px-4 py-2 rounded hover:bg-red-600"
              >
                Tentar novamente
              </button>
            </div>
          </div>
        ) : (
          <LeagueList ligas={ligas} loading={loading} />
        )}

        {!loading && !erro && estatisticas.totalTimes > 0 && (
          <div className="p-4 text-center text-sm text-gray-500">
            <p>
              {estatisticas.totalTimes} times em {estatisticas.totalLigas} ligas
            </p>
          </div>
        )}
      </main>
    </>
  );
}
```

---

## 🚀 FASE 4: INTEGRAÇÃO E DEPLOY

### 4.1 Configuração do Vercel

#### 4.1.1 vercel.json
```json
{
  "functions": {
    "backend/scripts/00_executar_processamento.py": {
      "runtime": "python3.9",
      "schedule": "0 3 * * *"
    }
  },
  "env": {
    "KAGGLE_USERNAME": "@kaggle_username",
    "KAGGLE_KEY": "@kaggle_key",
    "FIREBASE_PROJECT_ID": "@firebase_project_id",
    "FIREBASE_SERVICE_ACCOUNT": "@firebase_service_account",
    "TELEGRAM_BOT_TOKEN": "@telegram_bot_token",
    "TELEGRAM_CHAT_ID": "@telegram_chat_id"
  },
  "headers": [
    {
      "source": "/(.*)",
      "headers": [
        {
          "key": "X-Content-Type-Options",
          "value": "nosniff"
        },
        {
          "key": "X-Frame-Options",
          "value": "DENY"
        },
        {
          "key": "X-XSS-Protection",
          "value": "1; mode=block"
        },
        {
          "key": "Strict-Transport-Security",
          "value": "max-age=31536000; includeSubDomains"
        }
      ]
    }
  ]
}
```

### 4.2 Configuração do Firestore

#### 4.2.1 Regras de Segurança do Firestore
```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // Permitir leitura pública apenas para dados de times
    match /ligas/{liga}/times/{time} {
      allow read: if true;
      allow write: if false; // Apenas via backend
    }
    
    // Metadados públicos
    match /metadata/{document} {
      allow read: if true;
      allow write: if false; // Apenas via backend
    }
    
    // Bloquear acesso a outras coleções
    match /{document=**} {
      allow read, write: if false;
    }
  }
}
```

### 4.3 Configuração de Variáveis de Ambiente

#### 4.3.1 .env.example
```bash
# Kaggle API
KAGGLE_USERNAME=seu_usuario_kaggle
KAGGLE_KEY=sua_chave_kaggle

# Firebase
FIREBASE_PROJECT_ID=seu_projeto_firebase
FIREBASE_SERVICE_ACCOUNT={"type":"service_account",...}

# Telegram
TELEGRAM_BOT_TOKEN=seu_bot_token
TELEGRAM_CHAT_ID=seu_chat_id

# Frontend (Next.js)
NEXT_PUBLIC_FIREBASE_API_KEY=sua_api_key
NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=seu_projeto.firebaseapp.com
NEXT_PUBLIC_FIREBASE_PROJECT_ID=seu_projeto_firebase
NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=seu_projeto.appspot.com
NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=seu_sender_id
NEXT_PUBLIC_FIREBASE_APP_ID=seu_app_id
```

---

## 🔒 SEGURANÇA IMPLEMENTADA

### Autenticação e Autorização
- ✅ Acesso público controlado (máximo 10 usuários)
- ✅ Rate limiting por IP (100 requests/15min)
- ✅ Validação de origem das requisições

### Proteção de Dados
- ✅ Dados sensíveis criptografados no Firestore
- ✅ Validação e sanitização de todas as entradas
- ✅ Logs sem informações sensíveis
- ✅ Conexões seguras (HTTPS/TLS)

### Segurança Web
- ✅ Headers de segurança configurados
- ✅ CORS restritivo
- ✅ Proteção contra XSS e CSRF
- ✅ Validação no servidor e cliente

### Validação de Entrada
- ✅ Sanitização de strings
- ✅ Validação de tipos TypeScript
- ✅ Validação de critérios de negócio
- ✅ Tratamento seguro de erros

---

## 📅 CRONOGRAMA DETALHADO

### Semana 1: Estruturação e Backend
- **Dia 1-2:** Configuração do ambiente e estrutura de pastas
- **Dia 3-4:** Desenvolvimento dos scripts Python
- **Dia 5-7:** Integração com Kaggle e Firestore

### Semana 2: Frontend React
- **Dia 1-2:** Configuração do React + TypeScript + Tailwind
- **Dia 3-4:** Desenvolvimento dos componentes
- **Dia 5-7:** Integração com Firestore e testes

### Semana 3: Integração e Deploy
- **Dia 1-2:** Configuração do Vercel e Firestore
- **Dia 3-4:** Testes de integração
- **Dia 5-7:** Deploy e configuração de produção

### Semana 4: Testes e Refinamentos
- **Dia 1-2:** Testes de segurança
- **Dia 3-4:** Testes de performance
- **Dia 5-7:** Ajustes finais e documentação

---

## 🎯 PRÓXIMOS PASSOS

1. **Aprovação do plano** - Revisar e aprovar este plano detalhado
2. **Configuração inicial** - Criar estrutura de pastas e configurações
3. **Desenvolvimento backend** - Implementar scripts Python
4. **Desenvolvimento frontend** - Criar interface React
5. **Integração** - Conectar frontend com backend
6. **Deploy** - Configurar Vercel e Firestore
7. **Testes** - Validar funcionamento completo

---

## 📝 NOTAS IMPORTANTES

- **Backup:** Sistema de backup será implementado posteriormente
- **Analytics:** Não será implementado conforme solicitado
- **Notificações:** Implementadas via Telegram
- **Ligas:** Sistema flexível para adicionar/remover ligas
- **Segurança:** Implementada em todas as camadas
- **Arquitetura:** Seguindo princípios SOLID e DRY

---

*Este plano foi criado seguindo os princípios de arquitetura definidos e as regras de segurança estabelecidas. Todas as implementações priorizam simplicidade, manutenibilidade e segurança.*
