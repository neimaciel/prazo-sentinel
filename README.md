# ⏱️ Cálculo e Alerta de Prazos

> Contagem legal exata de prazos processuais — dias úteis (CPC), corridos (CLT/CPP), feriados por tribunal, dobras e suspensões — com timer cronometrado e alertas D-5/D-3/D-1.

**No dia a dia:** *São 17h49 de sexta-feira e a intimação da apelação acabou de cair no DJe. Você digita uma linha, e o sentinela responde: "prazo fatal 24/07, dia útil, sem feriado no TJPR no período, alertas agendados para D-5, D-3 e D-1". Você fecha o notebook e vai jantar em paz — o prazo mais perigoso da semana já está sob vigilância.*

## Por que usar

- ⏱️ **Contagem exata por regime** — dias úteis (CPC art. 219) × corridos (CLT art. 775, CPP art. 798), início da contagem conforme o meio de intimação (CPC art. 224 e 231)
- 📅 **Feriados forenses reais** — calendário por tribunal em `lib/`, editável pelo escritório
- ✖️2 **Dobras automáticas** — Fazenda/MP (art. 183/180), Defensoria (art. 186), litisconsortes (art. 229)
- 🛑 **Suspensão de fim de ano** — CPC art. 220 (20/12 a 20/01) aplicada automaticamente
- 🚨 **Runbook de emergência** — prazo perdido tem procedimento (justa causa, art. 223 §1º), não pânico
- 🔗 **Evidence chain** — ciência do prazo, cálculo e alertas registrados em log hash-chained (prova de diligência)

## Instalação por modelo de IA

| Plataforma | Como instalar |
|---|---|
| **Claude Code** (recomendado) | `git clone https://github.com/neimaciel/prazo-sentinel ~/.claude/skills/prazo-sentinel` → invocar com `/prazo-sentinel` |
| **Claude.ai / Claude Desktop** | Criar Projeto "Cálculo e Alerta de Prazos" → colar `SKILL.md` nas instruções → subir `workflows/`, `templates/` e `lib/` como conhecimento |
| **ChatGPT (GPT personalizado)** | Criar GPT → `SKILL.md` em *Instructions* → `workflows/`, `templates/`, `lib/` em *Knowledge* → ativar *Code Interpreter* para cálculos |
| **Gemini (Gem)** | Criar Gem "Cálculo e Alerta de Prazos" com `SKILL.md` nas instruções + arquivos anexados |
| **Gemini CLI** | Clonar o repo e referenciar o caminho no `GEMINI.md` do projeto |
| **Cursor / Windsurf / Codex CLI** | Clonar no repo do escritório e apontar `.cursor/rules` / `AGENTS.md` para `SKILL.md` |

> Regra de ouro: `SKILL.md` é sempre a **instrução de sistema**; `workflows/`, `templates/` e `lib/`
> são a **base de conhecimento**; `scripts/` (quando houver) só executa em plataformas com runtime.


## Comandos

```
/prazo-sentinel calcular            # contagem de prazo a partir da intimação
/prazo-sentinel agenda              # varredura semanal da carteira de prazos
/prazo-sentinel dobra               # verificar se o prazo dobra neste caso
/prazo-sentinel emergencia          # runbook de prazo perdido (justa causa)
```

## Estrutura

```
prazo-sentinel/
├── SKILL.md                        # orquestrador
├── workflows/
│   ├── contagem-prazo.md           # contagem exata passo a passo
│   ├── dobra-prazo.md              # quando o prazo dobra
│   ├── agenda-semanal.md           # rotina de segunda-feira
│   └── prazo-perdido.md            # emergência: justa causa
├── templates/
│   ├── controle-prazos.md          # planilha de controle
│   └── peticao-justa-causa.md      # CPC art. 223 §1º
├── lib/
│   ├── regras-contagem.md          # tabela de prazos por ato e regime
│   └── feriados-2026.md            # feriados nacionais + espaço p/ locais
├── scripts/prazo_calc.py           # calculadora executável
└── evidence/                       # log hash-chained (não versionado)
```

## Aviso — ferramenta de apoio, não substituto

Esta skill instrumenta o advogado; **não** substitui julgamento profissional.
Estratégia processual, decisão de acordo e casos sensíveis são decisão humana —
artefatos que exigem essa decisão saem marcados `STATUS: AGUARDANDO DECISÃO DO ADVOGADO`.
Toda citação legal deve ser conferida na fonte antes do protocolo.

---
**Mantenedor:** [@neimaciel](https://github.com/neimaciel) · Parte da suíte [skills-advocacia](https://github.com/neimaciel?tab=repositories) · MIT
