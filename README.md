# Central do Escritório

Central de comando do escritório para organizar o atendimento feito pelo WhatsApp Business. É um app de arquivo único (`index.html`) que abre no Chrome ou no Edge do notebook e também no celular.

## Telas
- **Início:** saudação, “Seu dia” (o que falta para zerar o dia) e um painel com o que está para responder, as promessas abertas e os compromissos de hoje.
- **WhatsApp:**
  - **Para responder:** conversas em que a última mensagem é do cliente ou do parceiro.
  - **O que prometi:** frases suas que parecem compromisso (“vou verificar”, “amanhã te mando”).
  - **Anexos para organizar:** fotos e PDFs recebidos. Você escolhe o cliente e o tipo de documento, com sugestão automática.
  - **Conversas importadas.**
- **Escritório:**
  - Funil de clientes.
  - Clientes, com a competência da JF-MA por município.
  - Documentos por parceiro e por cliente.
  - Agenda: perícias, audiências, prazos e retornos.
- **Financeiro:**
  - honorários com parcelas mensais;
  - cobrança do cliente pelo WhatsApp;
  - despesas e resultado do mês;
  - exportação em CSV;
  - repasse automático da comissão do parceiro (% definida no cadastro dele) quando o honorário é recebido, com o botão “Paguei e avisar no WhatsApp”.
- **Contratos e procurações automáticos:** no cliente, “📄 Contrato” gera o contrato (Ad Exitum ou % dos atrasados + salários de benefício) e a procuração ad judicia et extra, já preenchidos. Sai em PDF (pela impressão) ou em Word. Os honorários vêm da tabela por benefício (Ajustes › Contratos e honorários), e os textos dos modelos podem ser editados.
- **Parceiros (corretores):** clientes de cada parceiro, documentos pendentes e cobrança pelo WhatsApp.

## Como trazer as conversas do WhatsApp Business (sem nuvem de terceiros)
1. No celular: abra a conversa › ⋮ Mais › **Exportar conversa › Incluir mídia** › salve no **OneDrive**, na pasta `Importar WhatsApp`.
2. No notebook: em **Configurações e pasta**, conecte a pasta do OneDrive. A central lê as conversas novas sozinha, guarda os cadastros em `central-dados.json` e salva os documentos em `Documentos/Parceiro/Cliente/`.

Sem pasta conectada, use **📥 Importar conversa** e escolha o `.zip`.
