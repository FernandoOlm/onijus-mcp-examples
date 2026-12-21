# Fila de prazos jurídicos com IA — organizar sem substituir o advogado

> Exemplo 100% fictício do [OniJus](https://onijus.com.br/). Escritório,
> casos, clientes e prazos inventados. Nada aqui é parecer jurídico nem
> promessa de resultado. Quem opina, assina e decide é o advogado.

Escritório não perde prazo por falta de conhecimento jurídico. Perde por
falta de fila: prazo escondido em planilha, e-mail e memória de quem está
de férias é risco operacional, não rotina.

## Como a fila funciona (exemplo fictício)

| Ordem | Prazo fictício | Vence em | Responsável | Conferência |
|---|---|---|---|---|
| 1 | Contestação — caso fictício A | 2 dias | Advogada responsável | Humana, obrigatória |
| 2 | Manifestação — caso fictício B | 5 dias | Advogado responsável | Humana, obrigatória |
| 3 | Audiência — caso fictício C | 9 dias | Equipe | Humana, obrigatória |

Regras que o exemplo respeita:

1. **Vence primeiro, aparece primeiro** — fila ordenada por vencimento,
   com alerta antecipado, nunca lembrete solto.
2. **Conferência humana** — a IA organiza e alerta; quem confere o prazo
   e decide a peça é o advogado.
3. **Triagem mínima** — pelo WhatsApp, coletar só o necessário,
   classificar urgência e agendar, sem prometer resultado.
4. **Bot não é advogado** — atendimento automatizado nunca dá parecer
   jurídico como se fosse o profissional responsável.
5. **Sigilo e LGPD** — dado de cliente não vira exemplo público, não sai
   do ambiente do escritório e não alimenta conteúdo de marketing.

## Para o assistente do escritório

Prompt fictício de conferência diária:

```text
Liste a fila de prazos dos próximos 7 dias, do vencimento mais próximo
para o mais distante. Para cada item: tipo de ato, responsável e o que
falta preparar. Não redija peça nem opine sobre o mérito — só organize
e sinalize o que precisa da minha conferência.
```

Começar: https://onijus.com.br/ · Ecossistema CodeCrew:
https://github.com/FernandoOlm/codecrew-solucoes-ia-mcp-api
