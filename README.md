# Assistente do Motorista

Projeto de portfólio em Python que resolve um problema real de quem trabalha por aplicativo: saber, no fim de cada dia, se o ganho líquido cobre as contas do mês — e quanto separar em cada "caixinha".

A ideia nasceu da minha própria rotina como motorista: as contas mensais são divididas pelos dias trabalhados no mês, virando uma **meta diária**. Cada dia registrado é separado em caixinhas (casa, carro/PJ, manutenção e cofrinho), e o excedente reforça a reserva.

## O que ele faz

- Registra o fechamento do dia: **valor líquido**, **km totais**, **horas** e **espécie**.
- Calcula o ganho por **km total**, incluindo o km vazio rodando atrás de corrida.
- Separa o valor nas caixinhas seguindo a **meta diária configurada**.
- Em dia fraco, registra quanto **faltou** para a meta, em vez de esconder o buraco.
- Gera resumo do período: **média por dia** e **média por km** ao longo dos dias trabalhados, comparando com a meta. É a média, não um dia isolado, que diz se o trabalho se paga.
- Registrar a mesma data de novo **corrige** aquele dia, sem duplicar.

## Arquitetura

- `src/assistente_motorista/core.py` — regras de negócio puras (meta, separação, resumo), com `Decimal` para dinheiro.
- `src/assistente_motorista/storage.py` — persistência em **SQLite**, um registro por data.
- `src/assistente_motorista/cli.py` — interface de linha de comando.
- `tests/` — testes das regras de separação e do resumo.

## Tecnologias

- Python 3.11+
- `Decimal` para valores monetários
- SQLite
- Testes automatizados com pytest
- Sem dependências externas em tempo de execução (só biblioteca padrão)

## Como rodar

Requer Python 3.11+.

### Instalação

```bash
git clone https://github.com/ArthurBCarnoski/assistente-motorista.git
cd assistente-motorista
python -m venv .venv
```

Ative o ambiente virtual:

- Linux/macOS: `source .venv/bin/activate`
- Windows (PowerShell): `.venv\Scripts\Activate.ps1`

Depois instale o projeto:

```bash
pip install -e .
```

### Uso

Registrar o fechamento de um dia (data, valor líquido, km totais):

```bash
assistente-motorista registrar 2026-12-24 372 215
```

Saída:

```text
Fechamento 2026-12-24: R$ 372,00 em 215 km (R$ 1,73/km)
  Casa:        R$ 117,00
  Carro e PJ:  R$ 97,00
  Manutenção:  R$ 42,00
  Cofrinho:    R$ 116,00
  Meta de R$ 296,00 batida.
```

Ver o resumo de todos os dias registrados:

```bash
assistente-motorista resumo
```

Os registros ficam salvos automaticamente em `assistente.db` (SQLite), na pasta onde o comando é executado.

### Sem instalar (rodando do código-fonte)

Linux/macOS:

```bash
PYTHONPATH=src python3 -m assistente_motorista.cli registrar 2026-12-24 372 215
PYTHONPATH=src python3 -m assistente_motorista.cli resumo
```

Windows (PowerShell):

```powershell
$env:PYTHONPATH="src"
python -m assistente_motorista.cli registrar 2026-12-24 372 215
python -m assistente_motorista.cli resumo
```

## Testes

```bash
pip install pytest
pytest tests -q
```

## Próximos passos

- Versão web com FastAPI, para registrar o fechamento pelo celular através de um link.
- Bot de mensageria (registrar o dia por mensagem, como um agente).
- Relatório mensal com gráfico de média por km e por hora.
- Meta e caixinhas configuráveis por motorista.

## Autor

Arthur Bastos Carnoski — formado em Análise e Desenvolvimento de Sistemas, em transição para desenvolvimento de software com foco em Python, automação e agentes de IA.
