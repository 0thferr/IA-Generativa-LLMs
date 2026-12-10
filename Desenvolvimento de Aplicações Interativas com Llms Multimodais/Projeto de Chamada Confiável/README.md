# 02 - Do Projeto à Chamada Confiável

**Autoria acadêmica** · Thaís da Silva Ferreira  
**PUC Minas** · Pós-Graduação em IA Generativa e Aplicações com LLMs · Desenvolvimento de Aplicações Interativas com LLMs Multimodais

## Objetivo e tecnologias

Extrair dados fiscais em JSON validado, medir o consumo das chamadas e comparar prompts. O projeto usa Python, o SDK OpenAI para APIs compatíveis, python-dotenv, Pydantic, Pillow e pandas. O cliente centraliza retentativa, fallback, cache e registro de uso. O esquema confere o formato e as regras de negócio sinalizam casos para revisão.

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

Execute a partir de `projeto-multimodal/`, no ambiente virtual. No PowerShell, ative-o com `.\.venv\Scripts\Activate.ps1` ou use `.\.venv\Scripts\python.exe` no lugar de `python`.

| Prática | Comando | O que verificar |
| --- | --- | --- |
| 0 | `python praticas/p0_primeira_chamada.py` | Ambiente, credencial e primeira chamada |
| 1 | `python praticas/p1_nota_fiscal.py` | Extração de cupom e regras de negócio |
| 2 | `python praticas/p2_consumo.py` | Tokens, latência e projeção de custo |
| 3 | `python praticas/p3_prompts.py` | Acurácia por campo e tokens de zero-shot, few-shot e prompt visual |
| Quiz | `python praticas/quiz_encontro2.py` | Identificação, tema, respostas e justificativa da escolha de prompt |

O [guia do projeto](projeto-multimodal/README.md) detalha os módulos e o [Plano B no Colab](projeto-multimodal/notebooks/Plano_B_Colab.ipynb). O [registro de IA](projeto-multimodal/REGISTRO_IA.md) documenta o uso de assistentes.

## Resultados e pendências

Os [resultados simulados](RESULTADOS_SIMULADOS_NAO_REAIS.md) são material de estudo. A justificativa no quiz registra que ainda falta confirmar a variante vencedora com medições. Veja as [pendências da entrega](projeto-multimodal/PENDENCIAS_ENTREGA.md).

## Arquivos

- [`LEIA-ME.md`](LEIA-ME.md) — Tarefa 2 — Thaís da Silva Ferreira
- [`RESULTADOS_SIMULADOS_NAO_REAIS.md`](RESULTADOS_SIMULADOS_NAO_REAIS.md) — Resultados simulados — material de estudo (NÃO são execuções reais)
- [`projeto-multimodal/.env.example`](projeto-multimodal/.env.example) — Modelo de variáveis de ambiente, sem valores de chaves.
- [`projeto-multimodal/.gitignore`](projeto-multimodal/.gitignore) — Regras de exclusão do Git.
- [`projeto-multimodal/AGENTS.md`](projeto-multimodal/AGENTS.md) — Instruções para agentes de código (GitHub Copilot e outros)
- [`projeto-multimodal/PENDENCIAS_ENTREGA.md`](projeto-multimodal/PENDENCIAS_ENTREGA.md) — Pendências antes do envio
- [`projeto-multimodal/README.md`](projeto-multimodal/README.md) — Projeto multimodal · Desenvolvimento de Aplicações Interativas com LLMs Multimodais
- [`projeto-multimodal/REGISTRO_IA.md`](projeto-multimodal/REGISTRO_IA.md) — Registro do uso de assistentes de IA
- [`projeto-multimodal/dados/exemplos/.gitkeep`](projeto-multimodal/dados/exemplos/.gitkeep) — Mantém diretório vazio no Git.
- [`projeto-multimodal/logs/.gitkeep`](projeto-multimodal/logs/.gitkeep) — Mantém diretório vazio no Git.
- [`projeto-multimodal/notebooks/Plano_B_Colab.ipynb`](projeto-multimodal/notebooks/Plano_B_Colab.ipynb) — Plano B · Práticas do Encontro 2 no Google Colab
- [`projeto-multimodal/praticas/QUIZ.md`](projeto-multimodal/praticas/QUIZ.md) — Quiz · Encontro 2
- [`projeto-multimodal/praticas/p0_primeira_chamada.py`](projeto-multimodal/praticas/p0_primeira_chamada.py) — Prática 0 · Conferir o ambiente e fazer a primeira chamada pelo projeto.
- [`projeto-multimodal/praticas/p1_nota_fiscal.py`](projeto-multimodal/praticas/p1_nota_fiscal.py) — Prática 1 · Nota fiscal em JSON validado (Encontro 2, bloco 2.1).
- [`projeto-multimodal/praticas/p2_consumo.py`](projeto-multimodal/praticas/p2_consumo.py) — Prática 2 · Medindo consumo e protegendo as chamadas (Encontro 2, blocos 2.2 e 2.3).
- [`projeto-multimodal/praticas/p3_prompts.py`](projeto-multimodal/praticas/p3_prompts.py) — Prática 3 · Comparando prompts com um conjunto de teste (Encontro 2, bloco 2.4). Versão curta.
- [`projeto-multimodal/praticas/quiz_encontro2.py`](projeto-multimodal/praticas/quiz_encontro2.py) — Entrega do Encontro 2: identificação, tema do Trabalho Orientado, quiz e justificativa da Prática 3.
- [`projeto-multimodal/prompts/extracao_v1.md`](projeto-multimodal/prompts/extracao_v1.md) — Prompt de extração de nota fiscal · versão 1 (zero-shot)
- [`projeto-multimodal/prompts/extracao_visual.md`](projeto-multimodal/prompts/extracao_visual.md) — Prompt de extração de nota fiscal · versão visual (marcas numeradas)
- [`projeto-multimodal/requirements.txt`](projeto-multimodal/requirements.txt) — Dependências Python do projeto.
- [`projeto-multimodal/src/__init__.py`](projeto-multimodal/src/__init__.py) — Código do projeto multimodal. Cada módulo corresponde a uma etapa do ciclo de uma chamada.
- [`projeto-multimodal/src/cliente.py`](projeto-multimodal/src/cliente.py) — Cliente de LLM: a única porta de saída para os provedores (Encontro 2, blocos 2.1 a 2.3).
- [`projeto-multimodal/src/config.py`](projeto-multimodal/src/config.py) — Configuração do projeto: provedores, modelos e leitura das chaves.
- [`projeto-multimodal/src/esquemas.py`](projeto-multimodal/src/esquemas.py) — Esquemas Pydantic: o contrato da resposta do modelo (Encontro 2, bloco 2.1).
- [`projeto-multimodal/src/midia.py`](projeto-multimodal/src/midia.py) — Preparação de mídia: imagem para data URL, mensagens com várias imagens, recorte, marcas e cupons de exemplo.
- [`projeto-multimodal/src/prompts.py`](projeto-multimodal/src/prompts.py) — Leitura de prompts versionados na pasta prompts/ (Encontro 2, bloco 2.4).
- [`projeto-multimodal/src/uso.py`](projeto-multimodal/src/uso.py) — Registro de uso: uma linha por chamada em logs/uso.csv (Encontro 2, bloco 2.3).
- [`projeto-multimodal/src/validacao.py`](projeto-multimodal/src/validacao.py) — Regras de negócio: a terceira camada de validação (Encontro 2, bloco 2.1).
