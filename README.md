# Central de Organização do WhatsApp

App web de arquivo único (`index.html`) para organizar o atendimento de clientes pelo WhatsApp no escritório.

## Como usar
Abra o `index.html` no navegador (computador ou celular). Os dados ficam salvos **apenas neste navegador**. Os arquivos anexados também ficam no navegador. Use **Backup** com frequência (o backup inclui os arquivos) e **Restaurar** para levar os dados a outro aparelho.

## Funcionalidades
- **Corretores:** cadastro de corretores (WhatsApp, e-mail, região, PIX). Cada cliente fica vinculado a um corretor, com a contagem de clientes e de documentos pendentes por corretor.
- **Documentos por corretor e por cliente:** checklist de cada cliente com a situação de cada documento (pendente, recebido, conferido) e anexos em PDF ou foto. Os documentos aparecem agrupados por corretor, e um botão cobra as pendências pelo WhatsApp, do cliente ou do corretor (uma lista única com todos os clientes dele).
- **Funil (kanban):** etapas como Novo contato, Triagem, Aguardando documentos, Requerimento administrativo, Ação ajuizada, Aguardando perícia/audiência e Concluído. Para mudar a etapa, basta arrastar o cartão.
- **Competência territorial da JF-MA:** ao informar o município, o app mostra se o caso é da Seção Judiciária do Maranhão (São Luís) ou de uma das Subseções de Bacabal, Balsas, Caxias ou Imperatriz.
- **Mensagens prontas:** modelos editáveis com variáveis (`{primeiro_nome}`, `{vara}`, `{processo}`, `{docs}`, `{retorno}`…). A mensagem é enviada pelo WhatsApp (wa.me) já preenchida.
- **Retornos:** lista de retornos de hoje e atrasados.
- **Busca e filtros:** por nome, telefone, CPF, processo, etiqueta, área e Seção/Subseção.
- **Exportação:** backup em JSON e planilha CSV, que abre no Excel.
