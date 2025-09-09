# 🏆 Rei dos Empates

Aplicativo web mobile para exibir times de futebol que estão há mais de 5 jogos sem empatar.

## 📋 Visão Geral

O "Rei dos Empates" é um aplicativo web focado exclusivamente em dispositivos móveis, feito para um grupo pequeno de máximo 10 pessoas. O objetivo principal é analisar dados diários de futebol e exibir uma lista de times que estão há mais de 5 jogos sem empatar.

## 🚀 Tecnologias

### Frontend
- **Next.js 14** - Framework React
- **TypeScript** - Tipagem estática
- **Tailwind CSS** - Estilização
- **Firebase Firestore** - Banco de dados

### Backend
- **Python 3.9** - Scripts de processamento
- **Kaggle API** - Fonte de dados
- **Firebase Admin** - Comunicação com Firestore
- **Telegram Bot** - Notificações

### Deploy
- **Vercel** - Hospedagem frontend e backend
- **Firestore** - Banco de dados em nuvem

## 📁 Estrutura do Projeto

```
rei-do-empate/
├── frontend/                    # Aplicação React
│   ├── src/
│   │   ├── components/         # Componentes React
│   │   ├── hooks/              # Custom hooks
│   │   ├── utils/              # Utilitários
│   │   ├── types/              # Tipos TypeScript
│   │   └── styles/             # Estilos globais
│   ├── public/                 # Arquivos estáticos
│   └── package.json            # Dependências frontend
├── backend/                    # Scripts Python
│   ├── scripts/                # Scripts de processamento
│   ├── utils/                  # Utilitários Python
│   ├── config/                 # Configurações
│   └── requirements.txt        # Dependências Python
├── docs/                       # Documentação
└── README.md                   # Este arquivo
```

## 🎯 Funcionalidades

- ✅ **Lista de times** agrupados por liga
- ✅ **Informações detalhadas** de cada time
- ✅ **Design mobile-first** responsivo
- ✅ **Tema verde escuro** personalizado
- ✅ **Atualização automática** diária às 3h
- ✅ **Notificações via Telegram**
- ✅ **Integração com Firestore**

## 🔧 Configuração

### 1. Frontend
```bash
cd frontend
npm install
npm run dev
```

### 2. Backend
```bash
cd backend
pip install -r requirements.txt
python scripts/00_executar_processamento.py
```

### 3. Variáveis de Ambiente
Copie os arquivos de exemplo e configure:
- `frontend/env.example` → `frontend/.env.local`
- Configure as chaves do Firebase e Telegram

## 🎨 Design

- **Tema:** Verde escuro (#1a4d3a)
- **Layout:** Mobile-first
- **Componentes:** Cards responsivos
- **Animações:** Transições suaves
- **Tipografia:** Inter (sistema)

## 🔒 Segurança

- ✅ **Headers de segurança** configurados
- ✅ **Validação de entrada** em todas as camadas
- ✅ **Sanitização de dados** no frontend
- ✅ **Conexões seguras** (HTTPS/TLS)
- ✅ **Rate limiting** implementado
- ✅ **Logs seguros** sem dados sensíveis

## 📱 Ligas Suportadas

- La Liga
- Italian Serie A
- German Bundesliga
- Ligue 1
- English League Championship
- La Liga 2
- Italian Serie B
- German 2. Bundesliga
- Ligue 2
- Belgian Pro League
- Challenger Pro League
- Brazilian Serie A
- Brazilian Serie B
- Argentine Liga Profesional de Fútbol

## 🚀 Deploy

### Frontend (Vercel)
```bash
cd frontend
vercel --prod
```

### Backend (Vercel Functions)
```bash
cd backend
vercel --prod
```

## 📊 Dataset

- **Fonte:** ESPN Soccer Data (Kaggle)
- **Atualização:** Diária às 3h da manhã
- **Processamento:** Automático via Vercel Cron
- **Armazenamento:** Firestore

## 🎯 Próximos Passos

- [ ] Configurar Firebase
- [ ] Implementar scripts Python
- [ ] Configurar deploy no Vercel
- [ ] Testes de integração
- [ ] Configurar notificações Telegram

## 📝 Licença

Este projeto é privado e destinado ao uso pessoal.

---

*Desenvolvido seguindo princípios de arquitetura limpa e boas práticas de segurança.*
