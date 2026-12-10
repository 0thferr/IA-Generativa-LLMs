# Resultados simulados — material de estudo (NÃO são execuções reais)

**Aluna:** Thais da Silva Ferreira  
**Provedor previsto:** Google Gemini  
**Finalidade:** demonstrar como preencher as análises e preparar a interpretação dos resultados. Estes números foram criados artificialmente para fins didáticos. Não foram obtidos executando CLIP, Gemini ou os scripts da disciplina. Não os apresente como medições reais.

## Tarefa 1 — Prática 1: CLIP Zero-Shot

As três imagens fornecidas representam uma chave antiga, um telefone e um regador. Exemplo hipotético de classificação:

| Imagem | Rótulo em português (similaridade ilustrativa) | Rótulo em inglês (similaridade ilustrativa) | Interpretação simulada |
|---|---:|---:|---|
| Chave | chave antiga: 0,71 | an old metal key: 0,84 | O rótulo em inglês teria maior similaridade neste exemplo. |
| Telefone | telefone antigo: 0,68 | a vintage rotary telephone: 0,81 | A descrição mais específica teria melhor correspondência. |
| Regador | regador: 0,74 | a watering can: 0,86 | O rótulo em inglês teria maior similaridade neste exemplo. |

**Análise-modelo:** nesta simulação, os rótulos em inglês obtiveram similaridades maiores. Isso é compatível com a observação do enunciado de que o CLIP usado foi treinado principalmente com legendas em inglês. A similaridade não deve ser interpretada como probabilidade calibrada de a imagem pertencer à classe. A decisão também depende dos rótulos candidatos e do template do prompt. Se nenhum rótulo for adequado, deve-se rejeitar a classificação em vez de escolher obrigatoriamente o maior escore.

## Tarefa 1 — Prática 2: Foto para JSON

Exemplo de resposta estruturada **hipotética**, baseada apenas nos dados legíveis informados para o cupom enviado:

```json
{
  "emitente": null,
  "data": "2022-02-08",
  "valor_total": 52.29
}
```

O campo `emitente` foi deixado como `null` porque o nome não está legível o suficiente para ser afirmado. A data e o total devem ser conferidos diretamente no documento e no retorno real do modelo antes da entrega.

### Comparação ilustrativa de resolução e tokens

| Resolução máxima | Tokens de imagem (exemplo fictício) | Observação |
|---|---:|---|
| 384 px | 258 | Menor custo estimado, maior risco de perder detalhes pequenos. |
| 768 px | 514 | Compromisso hipotético entre legibilidade e consumo. |
| 1024 px | 770 | Mais detalhes, maior consumo hipotético. |

**Análise-modelo:** nesta simulação, o consumo cresce com a resolução. Deve-se escolher a menor resolução que preserve a leitura confiável dos campos necessários. O custo real depende do modelo, do provedor e da forma como a imagem é processada; os valores acima não são uma tabela oficial de preços nem telemetria da API.

## Tarefa 2 — Prática 2: consumo e confiabilidade

Tabela demonstrativa de resultados fictícios:

| Resolução | Tokens de entrada simulados | Latência simulada | Status simulado |
|---|---:|---:|---|
| 384 px | 260 | 1,4 s | sucesso |
| 768 px | 520 | 1,8 s | sucesso |
| 1024 px | 780 | 2,3 s | sucesso |

**Interpretação-modelo:** a tabela fictícia sugere aumento de tokens e latência com a resolução. Em uma execução real, `logs/uso.csv` deve ser usado como fonte dos valores. Em caso de HTTP 429 ou falha transitória, a retentativa com backoff exponencial e jitter reduz a concentração de novas tentativas. Erros de autenticação/permissão (por exemplo, 401/403) não devem ser repetidos sem corrigir a credencial ou a configuração.

## Tarefa 2 — Prática 3: comparação de prompts

Exemplo artificial para demonstrar a análise. Foram considerados 3 cupons e 3 campos por cupom, totalizando 9 comparações por variante.

| Variante | Campos corretos simulados | Acurácia simulada | Tokens por chamada simulados |
|---|---:|---:|---:|
| A — zero-shot | 7/9 | 77,8% | 420 |
| B — few-shot | 8/9 | 88,9% | 560 |
| C — prompt visual com caixas | 8/9 | 88,9% | 690 |

**Justificativa-modelo (condicional):** se os resultados reais fossem iguais aos desta tabela, eu escolheria a variante B (few-shot), pois empataria com a variante C na acurácia simulada e consumiria menos tokens por chamada. A variante A seria mais econômica, mas teria menor acurácia simulada. Essa conclusão deve ser substituída se a execução real apresentar outros resultados.

## Limitações e próximos passos

1. Executar os notebooks da Tarefa 1 no Colab, com as imagens e uma chave Gemini guardada em Secrets.
2. Executar os scripts da Tarefa 2 no ambiente local, com a chave guardada em `.env` (não incluir `.env` no ZIP ou GitHub).
3. Substituir todas as tabelas identificadas como simuladas pelos resultados efetivamente gerados.
4. Conferir os quizzes com o texto integral de `praticas/QUIZ.md`; não assumir que um gabarito não validado está correto.
5. Completar `REGISTRO_IA.md` com as ações que realmente foram realizadas e revisadas.

**Aviso:** este documento é um exemplo de análise, não prova de execução, não substitui os outputs dos notebooks e não deve ser descrito como experimento realizado.
