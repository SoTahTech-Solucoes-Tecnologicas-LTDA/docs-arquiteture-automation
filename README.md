# Script de Automação de Documentação Arquitetural

Ferramenta para geração automatizada de documentação arquitetural padronizada, versionada em Git e exportada para DOCX e PDF.

## Como funciona

```
config.yaml  +  Templates Markdown  →  gerar.py  →  Pandoc  →  DOCX / PDF
                 Diagramas .mmd     →  mmdc       →  SVG (incluído nos docs)
```

Todas as variáveis do projeto ficam centralizadas em `docs/arquitetura/config.yaml`. Os templates Jinja2 consomem esse arquivo e o Pandoc converte o resultado em documentos finais.

## Pré-requisitos

| Ferramenta | Versão mínima | Instalação |
|-----------|--------------|------------|
| Python | 3.8+ | https://python.org |
| Pandoc | 3.0+ | https://pandoc.org/installing.html |
| Mermaid CLI (`mmdc`) | 10.0+ | `npm install -g @mermaid-js/mermaid-cli` |
| Git | 2.0+ | https://git-scm.com/downloads |

## Configuração inicial

Execute **uma única vez** a partir da raiz do projeto:

```bash
# Linux / Mac
./docs/arquitetura/scripts/setup.sh

# Windows
docs\arquitetura\scripts\setup.bat
```

Isso cria o ambiente virtual `.venv` e instala `pyyaml` e `jinja2`.

## Configuração do projeto

Edite `docs/arquitetura/config.yaml` com os dados do projeto:

```yaml
projeto:
  nome: "Nome do Sistema"
  codigo: "sigla-projeto"
  versao: "1.0.0"

organizacao:
  fornecedor: "Capgemini"
  cliente: "Nome do Cliente"

ambientes:
  producao:
    url: "https://sistema.exemplo.gov.br"
    servidor: "srv-prd-01"
    banco_dados: "PostgreSQL 14"
```

## Gerando documentos

Execute sempre a partir da **raiz do projeto**.

### Todos os documentos de uma vez

```bash
# Linux / Mac
./docs/arquitetura/scripts/gerar-todos.sh

# Windows
docs\arquitetura\scripts\gerar-todos.bat
```

### Um documento específico

```bash
# Linux / Mac
./docs/arquitetura/scripts/gerar-institucional.sh
./docs/arquitetura/scripts/gerar-dev.sh
./docs/arquitetura/scripts/gerar-infra.sh
./docs/arquitetura/scripts/gerar-arquitetura.sh

# Windows
docs\arquitetura\scripts\gerar-institucional.bat
docs\arquitetura\scripts\gerar-dev.bat
docs\arquitetura\scripts\gerar-infra.bat
docs\arquitetura\scripts\gerar-arquitetura.bat
```

### Diretamente via Python

```bash
python docs/arquitetura/scripts/gerar.py --tipo institucional
python docs/arquitetura/scripts/gerar.py --tipo desenvolvedor
python docs/arquitetura/scripts/gerar.py --tipo infraestrutura
python docs/arquitetura/scripts/gerar.py --tipo arquitetura_geral
python docs/arquitetura/scripts/gerar.py --tipo arquitetura_modular
python docs/arquitetura/scripts/gerar.py --tipo arquitetura_funcional
python docs/arquitetura/scripts/gerar.py --tipo todos

# Pular renderização dos diagramas Mermaid
python docs/arquitetura/scripts/gerar.py --tipo todos --sem-diagramas
```

## Documentos gerados

Todos os arquivos são gerados em `docs/outputs/`:

| Arquivo | Descrição |
|---------|-----------|
| `arquitetura-institucional.docx/pdf` | Documento formal para aprovação e assinatura |
| `arquitetura-desenvolvedor.docx/pdf` | Guia técnico para a equipe de desenvolvimento |
| `infraestrutura.docx/pdf` | Inventário de ambientes, servidores e acessos |
| `arquitetura-geral.docx/pdf` | Visão macro e integrações entre sistemas |
| `arquitetura-modular.docx/pdf` | Relação entre módulos internos |
| `arquitetura-funcional.docx/pdf` | Fluxos e detalhamento por funcionalidade |

## Estrutura do projeto

```
script-automacao/
├── docs/
│   ├── arquitetura/
│   │   ├── config.yaml            # Configuração central (edite aqui)
│   │   ├── diagramas/             # Diagramas Mermaid (.mmd)
│   │   ├── scripts/
│   │   │   ├── gerar.py           # Motor principal de geração
│   │   │   ├── requirements.txt   # Dependências Python
│   │   │   ├── setup.sh / .bat    # Configuração do ambiente
│   │   │   └── gerar-*.sh / .bat  # Scripts por tipo de documento
│   │   ├── template/
│   │   │   └── template.docx      # Estilo corporativo Word
│   │   └── templates/             # Templates Jinja2 por tipo de documento
│   └── outputs/                   # Documentos gerados (saída)
└── README.md
```

## Dependências Python

Listadas em `docs/arquitetura/scripts/requirements.txt`:

```
pyyaml>=6.0
jinja2>=3.1
```

---

*Sistema de Automação de Documentação Arquitetural*
