# 04 - RAG Multimodal

**Autoria acadêmica** · Thaís da Silva Ferreira  
**PUC Minas** · Pós-Graduação em IA Generativa e Aplicações com LLMs · Desenvolvimento de Aplicações Interativas com LLMs Multimodais

## Objetivo e entrega

Registrar as decisões de recuperação para um assistente fiscal. O enunciado orienta fazer as práticas 6 a 9 e entregar somente o quiz preenchido. O arquivo local tem dez respostas, a descrição dos documentos pretendidos e as decisões sobre segmentação, busca e figuras.

## Estrutura, instalação e execução

O [quiz](quiz_encontro4.py) é um script Python sem dependências externas. Na pasta desta atividade, execute:

```powershell
python quiz_encontro4.py
```

O script confere o preenchimento e exibe as respostas. O projeto das práticas de RAG, seus manuais, o índice e os scripts de avaliação não constam no acervo desta atividade.

## Práticas e resultados relatados

O roteiro oficial cobre extração de texto e figuras (6), busca léxica, semântica e híbrida (7), respostas com citações (8) e avaliação da recuperação (9). BM25, ChromaDB, FastEmbed e CLIP fazem parte do roteiro ou das decisões descritas, enquanto o arquivo executável local usa apenas Python.

O quiz relata a escolha de BM25 com segmentos de 800 caracteres, sobreposição de 150 e descrições de figuras em cache. Registra 21 primeiros resultados corretos em 24 perguntas, Acerto@1 de 0,88, Acerto@5 de 1,00 e MRR de 0,93. Esses valores vêm do relato no quiz. Sem o conjunto de perguntas e os artefatos da avaliação, não foi possível reproduzi-los.

## Arquivos

- [`quiz_encontro4.py`](quiz_encontro4.py) — Entrega do Encontro 4: identificação, Trabalho Orientado, quiz e as decisões do seu RAG.
