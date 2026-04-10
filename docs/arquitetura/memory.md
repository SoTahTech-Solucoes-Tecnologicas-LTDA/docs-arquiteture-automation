---
erro: FileNotFound
data: 10/04/2026
dev: tasso
---
# Erro npx.cmd

## Na função def renderizar_diagramas():

- havia um erro de FileNotFound
``` python
    resultado = subprocess.run(
        ["npx.cmd","mmdc", "-i", str(mmd_file), "-o",str(svg_file)],
        cwd=ROOT_DIR,
        capture_output=True,
        text=True,
    )
```
- Essa função estava ["mmdc", "-i", str(mmd_file), "-o",str(svg_file)],
    sem o uso de cwd.

1. No CMD o comando funciona,
2. No geral.py dava erro.
3. Mesmo após inserir npx, não funcionava, apenas com npx.cmd
4. Erro pelo fato do python não reconhecer o path do programa.


---
name: Projeto script-automacao
description: Contexto do projeto de automação de documentação arquitetural para Capgemini/Bombeiros
type: project
---

# Resumo do projeto
Sistema de geração automatizada de documentação arquitetural (Docs as Code) para ser replicado em ~200 projetos.

**Por que existe:** Padronizar documentação arquitetural versionada em Git, com geração de DOCX/PDF para assinatura pelo cliente (Corpo de Bombeiros).

**Stack:** Python + Jinja2 + Pandoc + Mermaid CLI (mmdc) + YAML

**Estrutura central:**
- `docs/arquitetura/config.yaml` — todas as variáveis (equivalente ao .env)
- `docs/arquitetura/templates/*.md` — 6 templates Jinja2
- `docs/arquitetura/diagramas/*.mmd` — diagramas Mermaid
- `docs/arquitetura/scripts/gerar.py` — motor principal
- `docs/arquitetura/scripts/gerar-*.sh/.bat` — um script por tipo de documento
- `docs/outputs/` — todos os documentos gerados (DOCX e PDF)

**Tipos de documento gerados:**
- `institucional` — A1/A2 formal para assinatura
- `desenvolvedor` — guia técnico
- `infraestrutura` — compêndio de ambientes (DSV/HML/PRD)
- `arquitetura_geral` — visão macro
- `arquitetura_modular` — módulos e dependências
- `arquitetura_funcional` — fluxos por funcionalidade

**Como aplicar a cada novo projeto:**
1. Copiar toda a pasta `docs/arquitetura/` para o novo repositório
2. Preencher `docs/arquitetura/config.yaml` com os dados do projeto
3. Executar `docs/arquitetura/scripts/setup.bat` (ou .sh) para criar venv
4. Executar o script desejado (ex: `gerar-todos.bat`)

**Pré-requisitos:** Pandoc, mmdc (npm), Python 3.8+, pyyaml, jinja2