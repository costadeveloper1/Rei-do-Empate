Rei dos Empates: Resumo do Projeto
Visão Geral do Aplicativo

O "Rei dos Empates" é um aplicativo web focado exclusivamente em dispositivos móveis, feito para um grupo pequeno de no máximo 10 pessoas. O objetivo principal é analisar dados diários de futebol e exibir uma lista de times que estão há mais de 5 jogos sem empatar.

Funcionalidades e Conteúdo
Exibição dos Dados: O aplicativo deve exibir os times que se encaixam no critério (5+ jogos sem empatar), agrupados por liga. Se uma liga não tiver nenhum time com essa característica, ela não deve ser exibida.

Informações por Time: Para cada time na lista, o aplicativo deve mostrar o nome da equipe, o número de jogos sem empatar e a data do próximo jogo.

Atualização de Dados: Os dados devem ser atualizados diariamente às 3h da manhã. Se um time empatar ou não se encaixar mais no critério, ele deve ser removido da lista automaticamente.

Arquitetura e Tecnologias
Frontend (Site): O aplicativo será desenvolvido em React e estilizado com Tailwind CSS. Isso garantirá um design moderno, em tons de verde escuro, e otimizado para a experiência em celulares.

Backend (Automação): Um script em Python será o responsável por buscar os dados do Kaggle e fazer a análise. Este script será executado como uma Vercel Serverless Function agendada para rodar diariamente, sem custos.

Banco de Dados: Os dados processados pelo script Python serão enviados e armazenados no Firestore. O aplicativo React se conectará diretamente a esse banco para buscar e exibir as informações. Todas as ferramentas sugeridas (Vercel, Firestore e a automação) se encaixam na categoria de planos gratuitos, mantendo o projeto sem custos operacionais.

Design e Experiência do Usuário (UI/UX)
O design do aplicativo deve ser limpo e moderno, com um tema de cores em verde escuro, inspirando tecnologia. O nome "Rei dos Empates" e um logo devem ser exibidos de forma centralizada no topo da página.

A lista de ligas e times será exibida em uma única tela, com um layout que prioriza a leitura em telas pequenas. Para a usabilidade, as ligas podem ser organizadas em ordem alfabética ou pela quantidade de times na lista (a que tiver mais, aparece primeiro). Se nenhum time se encaixar no critério, o aplicativo deve exibir uma mensagem clara, como "Nenhum time encontrado. Volte mais tarde!".