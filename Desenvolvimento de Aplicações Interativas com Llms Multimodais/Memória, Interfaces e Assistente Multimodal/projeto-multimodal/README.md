# Projeto multimodal · Desenvolvimento de Aplicações Interativas com LLMs Multimodais

Modelo de projeto da disciplina (PUC Minas). Ele começa no Encontro 2 e cresce a cada encontro até virar o seu Trabalho Orientado.

**Encontro 3:** memória de conversa, streaming, PDFs, voz e as primeiras interfaces em Gradio e Streamlit (pasta `app/`), com uma prévia do Pydantic AI.

## Estrutura

```
projeto-multimodal/
├── .env.example      nomes das chaves, sem valores (copie para .env)
├── .gitignore        mantém .env, logs e dados privados fora do GitHub
├── requirements.txt  pacotes do projeto
├── AGENTS.md         regras do projeto para o GitHub Copilot e outros agentes
├── REGISTRO_IA.md    registro do uso de assistentes de IA (exigido no trabalho)
├── src/
│   ├── config.py     provedores, modelos, preços e leitura das chaves
│   ├── cliente.py    chamar_modelo, chamar_modelo_stream e transcrever
│   ├── contexto.py   memória da conversa: nenhuma, completa, janela ou resumo
│   ├── documentos.py PDFs: texto extraído ou página como imagem
│   ├── audio.py      transcrição e síntese de fala
│   ├── midia.py      imagens: redução, recorte, marcas, cupons de exemplo
│   ├── esquemas.py   classes Pydantic das respostas
│   ├── validacao.py  regras de negócio
│   ├── prompts.py    leitura dos prompts versionados
│   └── uso.py        registro de tokens, latência e custo em logs/uso.csv
├── prompts/          prompts versionados (.md)
├── praticas/         scripts das aulas e os quizzes
├── app/              interfaces em Gradio (extrator, assistente) e Streamlit (extrator, chat)
├── notebooks/        plano B: as mesmas práticas no Colab
├── dados/exemplos/   imagens de teste (geradas pelos scripts)
└── logs/             uso.csv (criado na primeira chamada)
```

## Como o código se conecta

O caminho de uma chamada da Prática 1 (as outras práticas seguem a mesma ideia):

```
praticas/p1_nota_fiscal.py          o roteiro: chama cada peça na ordem
 │
 ├─1─► src/midia.py      mensagem()       imagem vira data URL (reduzida)
 ├─2─► src/prompts.py    carregar()       lê prompts/extracao_v1.md
 │
 ├─3─► src/cliente.py    chamar_modelo()  a única porta de saída para os modelos
 │        a. já está no cache? devolve
 │        b. escolhe o provedor (principal e reserva)      ◄── src/config.py
 │        c. envia com timeout ───────────────► Groq ou Gemini (API na internet)
 │        d. 429 ou 5xx? espera com jitter e tenta de novo
 │        e. esquema recusado? desce um nível de saída
 │        f. registra o uso                                ──► src/uso.py → logs/uso.csv
 │        g. valida com o esquema                          ◄── src/esquemas.py (NotaFiscal)
 │
 └─4─► src/validacao.py  conferir()       regras de negócio: segue ou revisão humana
```

Cada arquivo tem uma responsabilidade: para trocar de provedor, mexa só em `config.py`; para mudar o formato da resposta, só em `esquemas.py`; para uma regra nova, só em `validacao.py`.

### E no assistente (Encontro 3)

```
você digita, envia imagem, PDF ou áudio no navegador
 │
 ▼
app/assistente.py   responder(message, history, memoria, ler_em_voz)   a interface: só orquestra
 │
 ├─ áudio? ──► src/audio.py      transcrever()      ──► Whisper no Groq (outro endpoint)
 ├─ PDF?   ──► src/documentos.py preparar_pdf()     texto das páginas digitais, imagem das escaneadas
 ├─ history ─► src/contexto.py   ler_historico_gradio() e montar_historico()   o que reenviar
 │
 ├─► src/cliente.py  chamar_modelo_stream()  ──► provedor ──► pedaços de texto ──► yield na tela
 │
 └─ voz?   ──► src/audio.py      sintetizar()       ──► MP3 tocado na interface
```

A API não guarda nada entre uma chamada e outra: o histórico é reenviado a cada pergunta, e `src/contexto.py` decide quanto dele reenviar.

## Preparação (uma vez)

1. Instale o **Python 3.10 ou mais novo** e o **VS Code**, com as extensões **Python** e **GitHub Copilot**.
2. Abra a pasta do projeto no VS Code (**Arquivo > Abrir Pasta**) e abra o terminal (**Terminal > Novo Terminal**).
3. Crie e ative o ambiente virtual:

   | Sistema | Criar | Ativar |
   | --- | --- | --- |
   | Windows | `python -m venv .venv` | `.venv\Scripts\activate` |
   | macOS e Linux | `python3 -m venv .venv` | `source .venv/bin/activate` |

   No Windows, se a ativação for bloqueada, rode uma vez: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
4. Instale os pacotes: `pip install -r requirements.txt`
   Depois, no VS Code, **Ctrl+Shift+P > Python: Select Interpreter** e escolha o Python que tem `.venv` no caminho.
5. Copie `.env.example` para `.env` e preencha a sua chave (Groq ou Gemini).
6. Confira tudo: `python praticas/p0_primeira_chamada.py`

## Práticas do Encontro 2

Rode sempre a partir da pasta raiz do projeto, com o ambiente virtual ativado.

| Prática | Comando | O que mostra |
| --- | --- | --- |
| 0 | `python praticas/p0_primeira_chamada.py` | ambiente, chaves e a primeira chamada |
| 1 | `python praticas/p1_nota_fiscal.py` | nota fiscal em JSON validado e regras de negócio |
| 2 | `python praticas/p2_consumo.py` | tokens por resolução, registro de uso e projeção de custo |
| 3 | `python praticas/p3_prompts.py` | três prompts comparados em um conjunto de teste |

Para usar a sua própria foto na Prática 1: `python praticas/p1_nota_fiscal.py dados/minha_nota.jpg` (sem dados pessoais).

**Entrega:** preencha `praticas/quiz_encontro2.py` (nome, tema do Trabalho Orientado, quiz e justificativa da Prática 3), rode-o e envie o link do repositório ou o `.zip` do projeto **sem o arquivo `.env` e sem a pasta `.venv`**.

## Práticas do Encontro 3

Se você já tinha o projeto do Encontro 2, rode de novo `pip install -r requirements.txt` (entraram `gradio`, `streamlit`, `pymupdf` e `edge-tts`).

| Prática | Comando | O que mostra |
| --- | --- | --- |
| 4 | `python praticas/p4_conversa.py` | a API não tem memória: 4 estratégias comparadas em tokens e no que o assistente lembra |
| 4 (livre) | `python praticas/p4_conversa.py --chat --estrategia janela` | conversa no terminal com streaming; `/imagem caminho`, `/memoria`, `/sair` |
| 5A | `python praticas/p5a_gradio_do_zero.py 1` (depois `2` e `3`) | Interface conta palavras e estima tokens. ChatInterface demonstra streaming. Blocks aceita imagem e tem o botão **Limpar** |
| 5B | `python app/extrator.py` | extrator em Gradio Blocks, com cupons de exemplo e comparação de resoluções |
| 5C | `streamlit run app/extrator_streamlit.py` | o mesmo extrator em Streamlit, com histórico em `st.session_state` |
| 5D | `python praticas/demo_app_como_api.py` | chama `/extrair` com o extrator Gradio aberto em outro terminal |
| 6 | `python app/assistente.py` | assistente multimodal com ChatInterface: imagem, PDF, áudio, memória, streaming e voz |
| Apoio | `streamlit run app/chat_streamlit.py` | o chat de texto em Streamlit, com a memória no `session_state` |
| Demo | `python praticas/demo_pydantic_ai.py` | prévia do Pydantic AI: o extrator como agente com `output_type=NotaFiscal` (requer `pip install "pydantic-ai-slim[openai]"`) |

Os apps em Gradio abrem em `http://127.0.0.1:7860`; os em Streamlit, em `http://localhost:8501`. Para parar, **Ctrl+C** no terminal. A síntese de fala usa o `edge-tts`, gratuito e sem chave, bom para protótipos; a transcrição precisa da chave do Groq.

**Entrega do Encontro 3:** preencha `praticas/quiz_encontro3.py` (nome, tema, interface imaginada, quiz de 11 perguntas e estratégia de memória), rode-o e envie como no Encontro 2.

### Como conferir as práticas

- **4.** Rode o roteiro e compare a tabela de tokens e a quinta resposta. Os tokens da tabela vêm das chamadas das perguntas. Consulte as chamadas extras com a etiqueta `resumo` em `logs/uso.csv`. O histórico completo reenvia cada vez mais contexto. A janela limita o histórico e o resumo adiciona uma chamada para preservar fatos de turnos antigos.
- **5A.** No passo 3, envie uma imagem, faça uma pergunta e use **Limpar** para apagar imagem, pergunta, resposta e consumo. No passo 1, o texto `uma frase simples` retorna 3 palavras e 4 tokens estimados, sem chave.
- **5B e 5C.** Use `dados/exemplos/cupom_exemplo.png` e `dados/exemplos/cupom_data_futura.png`. Os cupons são fictícios. Se os dados forem extraídos corretamente, o primeiro segue e o segundo exige revisão por data futura. Os exemplos têm lado maior de 686 px. O limite de 512 px reduz a imagem e os limites de 768 e 1024 px preservam a resolução original. O Qwen 3.8 27B do Groq cobra uma contagem fixa por imagem. A resolução pode mudar a leitura mesmo quando a contagem de tokens fica igual. [Documentação de visão do Groq](https://console.groq.com/docs/vision)
- **5C.** Faça as duas extrações na mesma aba para ver a tabela chegar a duas linhas. Gradio liga eventos a funções. Streamlit reexecuta o script e conserva a tabela em `st.session_state`. Ambos usam o mesmo cliente, esquema e regras em `src/`.
- **5D.** Consulte o endpoint `/extrair` no link de API no rodapé do Gradio. O script envia um cupom e imprime decisão, JSON e consumo. Se usar outra porta, passe o endereço como argumento.
- **6.** Comece pelo exemplo de R$ 42,90 e pergunte quanto ficaria para duas pessoas. Repita a segunda pergunta selecionando **nenhuma** no lugar de **janela**. Depois envie o cupom com data futura ou um PDF público sem dados pessoais. Confira a transcrição com uma pergunta gravada e o áudio com **Ler a resposta em voz alta**. O PDF digital também pode ser enviado sem pergunta.

### Validação em 30/11/2026

Ambiente de teste em Windows com Python 3.12, Gradio 6.32.0 e Streamlit 1.67.0.

| Etapa | Resultado observado |
| --- | --- |
| Quiz | O script exibiu a identificação e as 11 respostas e confirmou o preenchimento. |
| 4 | O roteiro e o chat foram exercitados com respostas controladas. Os históricos de nenhuma, completa, janela e resumo corresponderam às respectivas estratégias. A chamada com o cliente real parou por falta de chave. |
| 5A | Os três demos atenderam requisições locais. O contador retornou 3 palavras e 4 tokens estimados para `uma frase simples`. Com resposta controlada, o botão Limpar apagou os quatro campos no navegador. |
| 5B e 5D | O Gradio anunciou `/extrair`. Com saídas controladas, passou o cupom comum, encaminhou o cupom com data futura para revisão e devolveu a prévia nas três resoluções. O script cliente recebeu os quatro campos do endpoint. A chamada com o cliente real retornou a mensagem de chave ausente. |
| 5C | A página iniciou e, com respostas controladas, duas extrações preencheram duas linhas na mesma sessão. A limpeza esvaziou a tabela e uma sessão nova começou vazia. |
| 6 | Com respostas controladas, foram exercitados imagem, PDF digital sem pergunta, PDF escaneado, memória, streaming, painel e fluxo de transcrição. Uma chamada real ao serviço de síntese gerou um MP3 de 29.952 bytes a partir de texto de teste. |

As chamadas aos modelos exigem uma chave configurada em `.env`. O registro das ferramentas usadas está em `REGISTRO_IA.md`.

### Execução com o Groq em 30/11/2026

Modelo multimodal `qwen/qwen3.8-27b`. Os custos exibidos são estimativas pela tabela de referência do projeto.

**Prática 4.** Tokens de entrada informados pelo provedor para cada pergunta do roteiro.

| Pergunta | Nenhuma | Completa | Janela | Resumo |
| --- | ---: | ---: | ---: | ---: |
| 1 | 2.095 | 2.095 | 2.095 | 2.095 |
| 2 | 291 | 2.321 | 2.226 | 2.222 |
| 3 | 301 | 2.375 | 2.296 | 2.301 |
| 4 | 305 | 2.517 | 518 | 604 |
| 5 | 301 | 2.635 | 651 | 710 |
| Total nas perguntas | 3.293 | 11.943 | 7.786 | 7.932 |

A memória completa teve o maior crescimento após o primeiro envio e acertou estabelecimento e data na quinta pergunta. O resumo acertou o estabelecimento e não recuperou a data. A chamada extra de resumo consumiu 348 tokens de entrada e 101 de saída. Sem memória e com a janela de duas trocas do experimento, o modelo não recuperou o estabelecimento nem a data. A janela de quatro trocas do protótipo fiscal conserva mais contexto recente e evita a chamada adicional de resumo.

No modo de chat do terminal, a janela recuperou `FISCAL-314` na segunda pergunta, com 343 tokens de entrada. A estratégia nenhuma informou que não conseguia ver a mensagem anterior, com 293 tokens de entrada.

**Prática 5.** O passo 2 do Gradio respondeu à pergunta sobre janela de contexto com streaming. No passo 3, o modelo leu o total de R$ 42,90 na imagem. O botão Limpar foi verificado separadamente no navegador.

| Limite (px) | Prévia do cupom comum | Tokens de entrada | Total extraído | Decisão |
| --- | --- | --- | --- | --- |
| 512 | 448 × 512 px | 1.518 | R$ 42,90 | Revisão por data ausente ou inválida |
| 768 | 600 × 686 px | 1.518 | R$ 42,90 | Revisão por data ausente ou inválida |
| 1024 | 600 × 686 px | 1.518 | R$ 42,90 | Revisão por data ausente ou inválida |

O teste de 768 px foi feito pelo cliente da API e reaproveitado na comparação. Como 768 e 1024 px enviam os mesmos pixels, a comparação em 1024 reaproveitou a resposta do cache. A chamada nova em 512 px informou a mesma contagem de entrada. O cupom com data futura retornou o total de R$ 56,29 e também foi encaminhado para revisão por data ausente ou inválida. O teste controlado verificou a regra específica de data futura quando o campo está preenchido. O Streamlit registrou duas linhas na mesma sessão e marcou os dois cupons para revisão. A demonstração da API devolveu a decisão, a nota estruturada e o consumo de uma chamada real.

**Prática 6.** O assistente leu um PDF digital de teste enviado sem pergunta e identificou R$ 42,90. A opção de leitura em voz alta retornou um MP3. No navegador, um microfone virtual reproduziu uma frase de teste. O Groq Whisper transcreveu a pergunta e repetiu um fragmento no fim, reproduzido em loop pelo dispositivo virtual. A interface mostrou a transcrição antes da resposta do modelo.

No navegador, a memória em janela reenviou duas mensagens e usou o total anterior de R$ 42,90 para calcular R$ 21,45 por pessoa. O painel informou 1.743 tokens de entrada e 60 de saída. Com a mesma pergunta pela API e a estratégia nenhuma, o painel mostrou zero mensagens reenviadas, 292 tokens de entrada e 95 de saída. A resposta pediu o total ou o reenvio do cupom.

O prompt fiscal também foi exercitado com recortes de três comprovantes reais publicados em prestações de contas. Os recortes enviados continham somente a parte relevante, sem identificadores de pessoas, chaves fiscais ou códigos para consulta.

- **Caso 1.** O modelo leu R$ 132,92, igual ao total impresso. Mencionou a forma de pagamento sem apoio no recorte enviado. [Comprovante, página 17](https://abna.na.org.br/wp-content/uploads/2024/08/csrgsp-ATA-08-CSA-Vale-Historico-ago.24.pdf#page=17)
- **Caso 2.** O modelo sugeriu R$ 254,41 com ressalva no primeiro teste. Ao repetir em uma sessão vazia, informou que não conseguia ler o total com segurança. O valor permanece inconclusivo. [Comprovante, página 18](https://www.adpf.org.br/adpf/imagens/prestacao_contas_1/2748_Prestacao_de_Contas_da_DR_PI__abril_e_maio_de_2023.pdf#page=18)
- **Caso 3.** O modelo identificou R$ 1.840,37 a pagar, formado pelo total de R$ 1.837,77 mais R$ 2,60 de acréscimo. Os três números foram confirmados no recorte e a resposta se repetiu em uma sessão vazia. [Comprovante, página 29](https://www.adpf.org.br/adpf/imagens/prestacao_contas_1/3663_Prestacao_de_Contas_da_DR_DF__marco_de_2026.pdf#page=29)

## Plano B

Se o ambiente local não funcionar, use `notebooks/Plano_B_Colab.ipynb` no Google Colab: ele roda os mesmos scripts, com as chaves nos Secrets do Colab.

## Segurança

- A chave nunca vai no código. Se vazar, apague-a no site do provedor e crie outra.
- Antes de cada `git commit`, confira que o `.env` não aparece em `git status`.
