# Assistente do Motorista

Projeto de portfólio em Python que resolve um problema real de quem trabalha
por aplicativo: saber, no fim de cada dia, se o ganho líquido cobre as contas
do mês — e quanto separar em cada caixinha.

A ideia nasceu da minha própria rotina como motorista: as contas mensais são
divididas pelos dias trabalhados no mês, virando uma meta diária. Cada dia
registrado é separado em caixinhas (casa, carro/PJ, manutenção e cofrinho),
e o excedente reforça a reserva.

## O que ele faz

- Registra o fechamento do dia: valor líquido, km totais, horas e espécie.
- Calcula o ganho por km total (incluindo km vazio atrás de corrida).
- Separa o valor nas caixinhas seguindo a meta diária configurada.
- Em dia fraco, registra quanto faltou em vez de esconder o buraco.
- Mostra a média por dia e por km ao longo dos dias trabalhados, comparando
  com a meta — é a média, não um dia isolado, que diz se o trabalho se paga.

## Como rodar

Requer Python 3.11+. Sem dependências externas (só biblioteca padrão).

```bash
cd assistente-motorista
PYTHONPATH=src python3 -m assistente_motorista.cli registrar 2026-12-24 372 215
PYTHONPATH=src python3 -m assistente_motorista.cli resumo
```

Saída do primeiro comando:

```text
Fechamento 2026-12-24: R$ 372,00 em 215 km (R$ 1,73/km)
  Casa:        R$ 117,00
  Carro e PJ:  R$ 97,00
  Manutenção:  R$ 42,00
  Cofrinho:    R$ 116,00
  Meta de R$ 296,00 batida.
```

## Testes

```bash
PYTHONPATH=src python3 -m pytest tests -q
```

## Estrutura

- `src/assistente_motorista/core.py` — regras de negócio puras (meta, separação, resumo), com `Decimal` para dinheiro.
- `src/assistente_motorista/storage.py` — persistência em SQLite.
- `src/assistente_motorista/cli.py` — interface de linha de comando.
- `tests/` — testes das regras de separação e do resumo.

## Próximos passos

- API com FastAPI para registrar o fechamento pelo celular.
- Integração com mensageria (registrar o dia por mensagem, como um agente).
- Relatório mensal com gráfico de média por km e por hora.
