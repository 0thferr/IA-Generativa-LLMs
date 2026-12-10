# 01 - Do Pixel à Aplicação Multimodal

**Autoria acadêmica** · Thaís da Silva Ferreira  
**PUC Minas** · Pós-Graduação em IA Generativa e Aplicações com LLMs · Desenvolvimento de Aplicações Interativas com LLMs Multimodais

## Objetivo e práticas

Explorar a relação entre texto e imagem e transformar uma foto de cupom em dados estruturados.

1. [Classificação zero-shot](Tarefa1/Pratica1_CLIP.ipynb). O notebook usa Python, PyTorch, Transformers e Pillow com o modelo `openai/clip-vit-base-patch32`. Compara rótulos em português e inglês, templates, softmax e rejeição de rótulos inadequados.
2. [Foto para JSON](Tarefa1/Pratica2_Foto_JSON.ipynb). O notebook usa o cliente Python da OpenAI para chamar uma API compatível e Pillow para tratar a imagem. Extrai emitente, data e total, confere os campos com o documento e compara os tokens por resolução.

## Instalação e execução

Abra os dois notebooks no Google Colab e execute as células em ordem, incluindo as de configuração. A Prática 1 baixa os pesos do CLIP e dispensa chave. Envie três fotos ao formulário de upload. A Prática 2 usa uma chave cadastrada nos Secrets do Colab, como `GEMINI_API_KEY` ou `GROQ_API_KEY`, com acesso permitido ao notebook. Envie a foto de um cupom sem dados pessoais e confira manualmente os valores legíveis antes de medir o acerto.

## Resultados e escopo

O acervo contém dois notebooks e quatro imagens de referência. A autoria das fotos de referência e as medições de acurácia e tokens não foram confirmadas nesta revisão. As saídas ilustrativas servem como material de estudo. A Prática 3 em Gradio era opcional no enunciado e seu notebook não consta nesta pasta.

## Arquivos

- [`Imagens/chave.jpg`](Imagens/chave.jpg) — Imagem de exemplo da atividade; revisar privacidade e autorização antes de publicação pública.
- [`Imagens/cupom_fiscal.jpg`](Imagens/cupom_fiscal.jpg) — Imagem de exemplo da atividade; revisar privacidade e autorização antes de publicação pública.
- [`Imagens/regador.jpg`](Imagens/regador.jpg) — Imagem de exemplo da atividade; revisar privacidade e autorização antes de publicação pública.
- [`Imagens/telefone.jpg`](Imagens/telefone.jpg) — Imagem de exemplo da atividade; revisar privacidade e autorização antes de publicação pública.
- [`LEIA-ME.md`](LEIA-ME.md) — Tarefa 1 — Thaís da Silva Ferreira
- [`Tarefa1/Pratica1_CLIP.ipynb`](Tarefa1/Pratica1_CLIP.ipynb) — Prática 1 · Classificando imagens com CLIP, sem treinar nada
- [`Tarefa1/Pratica2_Foto_JSON.ipynb`](Tarefa1/Pratica2_Foto_JSON.ipynb) — Prática 2 · Da foto ao JSON: a primeira chamada multimodal via API
