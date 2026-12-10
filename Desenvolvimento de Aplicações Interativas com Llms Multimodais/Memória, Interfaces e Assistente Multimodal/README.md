# 03 - Memória, Interfaces e Assistente Multimodal

**Autoria acadêmica** · Thaís da Silva Ferreira  
**PUC Minas** · Pós-Graduação em IA Generativa e Aplicações com LLMs · Desenvolvimento de Aplicações Interativas com LLMs Multimodais

## Objetivo e tecnologias

Construir e testar um assistente para conferência de cupons fiscais com entradas de texto, imagem, PDF e áudio. O projeto em Python usa Gradio e Streamlit nas interfaces, o SDK OpenAI para provedores compatíveis, Pydantic nas saídas estruturadas, Pillow para imagens, PyMuPDF para PDFs e edge-tts para síntese de voz.

## Instalação no Windows

Use Python 3.10 ou mais recente e execute no PowerShell, a partir da pasta desta atividade.

```powershell
Set-Location projeto-multimodal
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path -LiteralPath .env)) { Copy-Item -LiteralPath .env.example -Destination .env }
```

Preencha localmente a chave do provedor em `.env`, conforme [.env.example](projeto-multimodal/.env.example). Mantenha as chaves fora do código e use cupons fictícios ou exemplos sem dados pessoais.

## Execução e práticas

Execute em `projeto-multimodal/` com o ambiente virtual ativo ou substitua `python` por `.\.venv\Scripts\python.exe`.

| Prática | Comando | O que verificar |
| --- | --- | --- |
| 4 | `python praticas/p4_conversa.py` | Memória nenhuma, completa, em janela e por resumo |
| 5A | `python praticas/p5a_gradio_do_zero.py 1` | Três demos de Gradio, selecionadas pelos argumentos 1, 2 e 3 |
| 5B | `python app/extrator.py` | Extrator Gradio e revisão de cupons |
| 5C | `python -m streamlit run app/extrator_streamlit.py` | Extrator e histórico na sessão Streamlit |
| 5D | `python praticas/demo_app_como_api.py` | Cliente do endpoint com o extrator Gradio em outro terminal |
| 6 | `python app/assistente.py` | Chat com anexos, memória, streaming e voz |
| Apoio | `python -m streamlit run app/chat_streamlit.py` | Chat de texto em Streamlit |
| Quiz | `python praticas/quiz_encontro3.py` | Identificação, respostas, interface e estratégia de memória |

## Resultados registrados

O [README do projeto](projeto-multimodal/README.md#execução-com-o-groq-em-30112026) registra testes controlados e execuções com Groq em 30/11/2026. Na Prática 4, as cinco perguntas somaram 11.943 tokens de entrada com memória completa e 7.786 com janela. No extrator, o modelo leu R$ 42,90 no cupom fictício e o encaminhou à revisão por data ausente ou inválida. No assistente, uma sessão com memória recuperou o total anterior e calculou R$ 21,45 por pessoa. Os valores são do registro anterior. As chamadas não foram repetidas nesta organização.

## Arquivos

- [`projeto-multimodal/.env.example`](projeto-multimodal/.env.example) — Modelo de variáveis de ambiente, sem valores de chaves.
- [`projeto-multimodal/.gitignore`](projeto-multimodal/.gitignore) — Regras de exclusão do Git.
- [`projeto-multimodal/AGENTS.md`](projeto-multimodal/AGENTS.md) — Instruções para agentes de código (GitHub Copilot e outros)
- [`projeto-multimodal/README.md`](projeto-multimodal/README.md) — Projeto multimodal · Desenvolvimento de Aplicações Interativas com LLMs Multimodais
- [`projeto-multimodal/REGISTRO_IA.md`](projeto-multimodal/REGISTRO_IA.md) — Registro do uso de assistentes de IA
- [`projeto-multimodal/app/assistente.py`](projeto-multimodal/app/assistente.py) — Prática 6 · Assistente multimodal com gr.ChatInterface (Encontro 3, blocos 3.1 a 3.4).
- [`projeto-multimodal/app/chat_streamlit.py`](projeto-multimodal/app/chat_streamlit.py) — O chat de texto em Streamlit, usando o mesmo src/ do assistente em Gradio (Encontro 3, bloco 3.3).
- [`projeto-multimodal/app/extrator.py`](projeto-multimodal/app/extrator.py) — Prática 5B · Extrator de notas fiscais com interface em Gradio Blocks (Encontro 3, bloco 3.3).
- [`projeto-multimodal/app/extrator_streamlit.py`](projeto-multimodal/app/extrator_streamlit.py) — Prática 5C · O mesmo extrator de notas fiscais, agora em Streamlit (Encontro 3, bloco 3.3).
- [`projeto-multimodal/dados/exemplos/.gitkeep`](projeto-multimodal/dados/exemplos/.gitkeep) — Mantém diretório vazio no Git.
- [`projeto-multimodal/dados/exemplos/cupom_conversa.png`](projeto-multimodal/dados/exemplos/cupom_conversa.png) — Imagem de exemplo da atividade; revisar privacidade e autorização antes de publicação pública.
- [`projeto-multimodal/dados/exemplos/cupom_data_futura.png`](projeto-multimodal/dados/exemplos/cupom_data_futura.png) — Imagem de exemplo da atividade; revisar privacidade e autorização antes de publicação pública.
- [`projeto-multimodal/dados/exemplos/cupom_exemplo.png`](projeto-multimodal/dados/exemplos/cupom_exemplo.png) — Imagem de exemplo da atividade; revisar privacidade e autorização antes de publicação pública.
- [`projeto-multimodal/logs/.gitkeep`](projeto-multimodal/logs/.gitkeep) — Mantém diretório vazio no Git.
- [`projeto-multimodal/notebooks/Plano_B_Colab.ipynb`](projeto-multimodal/notebooks/Plano_B_Colab.ipynb) — Plano B · Práticas dos Encontros 2 e 3 no Google Colab
- [`projeto-multimodal/praticas/QUIZ.md`](projeto-multimodal/praticas/QUIZ.md) — Quiz · Encontro 2
- [`projeto-multimodal/praticas/QUIZ3.md`](projeto-multimodal/praticas/QUIZ3.md) — Quiz do Encontro 3 · Assistentes e chatbots multimodais
- [`projeto-multimodal/praticas/demo_app_como_api.py`](projeto-multimodal/praticas/demo_app_como_api.py) — Demonstração · O seu app em Gradio também é uma API (Encontro 3).
- [`projeto-multimodal/praticas/demo_pydantic_ai.py`](projeto-multimodal/praticas/demo_pydantic_ai.py) — Demonstração · Uma prévia do Pydantic AI (Encontro 3, apresentado pelo professor; aprofundado no Encontro 4).
- [`projeto-multimodal/praticas/p0_primeira_chamada.py`](projeto-multimodal/praticas/p0_primeira_chamada.py) — Prática 0 · Conferir o ambiente e fazer a primeira chamada pelo projeto.
- [`projeto-multimodal/praticas/p1_nota_fiscal.py`](projeto-multimodal/praticas/p1_nota_fiscal.py) — Prática 1 · Nota fiscal em JSON validado (Encontro 2, bloco 2.1).
- [`projeto-multimodal/praticas/p2_consumo.py`](projeto-multimodal/praticas/p2_consumo.py) — Prática 2 · Medindo consumo e protegendo as chamadas (Encontro 2, blocos 2.2 e 2.3).
- [`projeto-multimodal/praticas/p3_prompts.py`](projeto-multimodal/praticas/p3_prompts.py) — Prática 3 · Comparando prompts com um conjunto de teste (Encontro 2, bloco 2.4). Versão curta.
- [`projeto-multimodal/praticas/p4_conversa.py`](projeto-multimodal/praticas/p4_conversa.py) — Prática 4 · A API não tem memória: comparando estratégias de contexto (Encontro 3, bloco 3.2).
- [`projeto-multimodal/praticas/p5a_gradio_do_zero.py`](projeto-multimodal/praticas/p5a_gradio_do_zero.py) — Prática 5A · Gradio do zero, em três passos (Encontro 3, bloco 3.3).
- [`projeto-multimodal/praticas/quiz_encontro2.py`](projeto-multimodal/praticas/quiz_encontro2.py) — Entrega do Encontro 2: identificação, tema do Trabalho Orientado, quiz e justificativa da Prática 3.
- [`projeto-multimodal/praticas/quiz_encontro3.py`](projeto-multimodal/praticas/quiz_encontro3.py) — Entrega do Encontro 3: identificação, Trabalho Orientado, quiz e reflexão sobre a interface.
- [`projeto-multimodal/prompts/assistente_v1.md`](projeto-multimodal/prompts/assistente_v1.md) — Prompt do assistente multimodal · versão 1 (Encontro 3)
- [`projeto-multimodal/prompts/extracao_v1.md`](projeto-multimodal/prompts/extracao_v1.md) — Prompt de extração de nota fiscal · versão 1 (zero-shot)
- [`projeto-multimodal/prompts/extracao_visual.md`](projeto-multimodal/prompts/extracao_visual.md) — Prompt de extração de nota fiscal · versão visual (marcas numeradas)
- [`projeto-multimodal/prompts/resumo_conversa.md`](projeto-multimodal/prompts/resumo_conversa.md) — Prompt de resumo da conversa · versão 1 (memória por sumarização, Encontro 3)
- [`projeto-multimodal/requirements.txt`](projeto-multimodal/requirements.txt) — Dependências Python do projeto.
- [`projeto-multimodal/src/__init__.py`](projeto-multimodal/src/__init__.py) — Código do projeto multimodal. Cada módulo corresponde a uma etapa do ciclo de uma chamada.
- [`projeto-multimodal/src/audio.py`](projeto-multimodal/src/audio.py) — Voz: transcrição (fala para texto) e síntese (texto para fala) (Encontro 3, bloco 3.4).
- [`projeto-multimodal/src/cliente.py`](projeto-multimodal/src/cliente.py) — Cliente de LLM: a única porta de saída para os provedores (Encontros 2 e 3).
- [`projeto-multimodal/src/config.py`](projeto-multimodal/src/config.py) — Configuração do projeto: provedores, modelos e leitura das chaves.
- [`projeto-multimodal/src/contexto.py`](projeto-multimodal/src/contexto.py) — Gerenciamento de contexto da conversa (Encontro 3, bloco 3.2).
- [`projeto-multimodal/src/documentos.py`](projeto-multimodal/src/documentos.py) — Documentos PDF: páginas como imagem e texto extraído (Encontro 3, bloco 3.4; estratégias vistas no Encontro 2).
- [`projeto-multimodal/src/esquemas.py`](projeto-multimodal/src/esquemas.py) — Esquemas Pydantic: o contrato da resposta do modelo (Encontro 2, bloco 2.1).
- [`projeto-multimodal/src/midia.py`](projeto-multimodal/src/midia.py) — Preparação de mídia: imagem para data URL, mensagens com várias imagens, recorte, marcas e cupons de exemplo.
- [`projeto-multimodal/src/prompts.py`](projeto-multimodal/src/prompts.py) — Leitura de prompts versionados na pasta prompts/ (Encontro 2, bloco 2.4).
- [`projeto-multimodal/src/uso.py`](projeto-multimodal/src/uso.py) — Registro de uso: uma linha por chamada em logs/uso.csv (Encontro 2, bloco 2.3; áudio no Encontro 3).
- [`projeto-multimodal/src/validacao.py`](projeto-multimodal/src/validacao.py) — Regras de negócio: a terceira camada de validação (Encontro 2, bloco 2.1).
