---
title: "{{ config.tipos_documento.desenvolvedor.titulo }}"
subtitle: "{{ config.projeto.nome }} — v{{ config.projeto.versao }}"
author: "{{ config.organizacao.fornecedor }}"
date: "{{ config.projeto.data_revisao }}"
lang: pt-BR
---

> **Audiência:** Equipe de desenvolvimento | **Versão:** {{ config.projeto.versao }} | **Data:** {{ config.projeto.data_revisao }}

---

# 1. Visão Geral do Sistema

{{ config.projeto.descricao }}

**Projeto:** {{ config.projeto.nome }}
**Código:** `{{ config.projeto.codigo }}`
**Fornecedor:** {{ config.organizacao.fornecedor }}
**Cliente:** {{ config.organizacao.cliente }}

---

# 2. Arquitetura do Sistema

## 2.1 Visão Geral

![Arquitetura Geral](docs/arquitetura/diagramas/arquitetura-geral.svg)

## 2.2 Arquitetura Modular

![Arquitetura Modular](docs/arquitetura/diagramas/arquitetura-modular.svg)

---

# 3. Componentes

{% for c in config.componentes %}
## 3.{{ loop.index }}. {{ c.nome }}

| Campo | Valor |
|-------|-------|
| **Tipo** | {{ c.tipo }} |
| **Tecnologia** | {{ c.tecnologia }} |
| **Descrição** | {{ c.descricao }} |

{% endfor %}

---

# 4. Integrações e Dependências

{% for i in config.integracoes %}
## 4.{{ loop.index }}. {{ i.nome }}

| Campo | Valor |
|-------|-------|
| **Tipo** | {{ i.tipo }} |
| **Versão Mínima** | {{ i.versao_minima }} |
| **Obrigatório** | {{ 'Sim' if i.obrigatorio else 'Não' }} |
| **Instalação** | {{ i.instalacao }} |
| **Descrição** | {{ i.descricao }} |

{% endfor %}

---

# 5. Ambientes

## 5.1 Tabela de Ambientes

| Ambiente | Sigla | URL | Servidor | Banco de Dados |
|----------|-------|-----|----------|---------------|
| Desenvolvimento | {{ config.ambientes.desenvolvimento.sigla }} | {{ config.ambientes.desenvolvimento.url or '—' }} | {{ config.ambientes.desenvolvimento.servidor or '—' }} | {{ config.ambientes.desenvolvimento.banco_dados or '—' }} |
| Homologação | {{ config.ambientes.homologacao.sigla }} | {{ config.ambientes.homologacao.url or '—' }} | {{ config.ambientes.homologacao.servidor or '—' }} | {{ config.ambientes.homologacao.banco_dados or '—' }} |
| Produção | {{ config.ambientes.producao.sigla }} | {{ config.ambientes.producao.url or '—' }} | {{ config.ambientes.producao.servidor or '—' }} | {{ config.ambientes.producao.banco_dados or '—' }} |

## 5.2 Diagrama de Infraestrutura

![Infraestrutura e Ambientes](docs/arquitetura/diagramas/infraestrutura.svg)

---

# 6. Repositório e Pipeline

| Campo | Valor |
|-------|-------|
| **Tipo** | {{ config.repositorio.tipo }} |
| **URL** | {{ config.repositorio.url or '—' }} |
| **Branch Principal** | `{{ config.repositorio.branch_principal }}` |
| **Pipeline CI/CD** | {{ config.repositorio.pipeline_ci or '—' }} |

---

# 7. Configuração do Ambiente de Desenvolvimento

## 7.1 Dependências necessárias

{% for i in config.integracoes -%}
- **{{ i.nome }}** (v{{ i.versao_minima }}+): {{ i.instalacao }}
{% endfor %}

## 7.2 Gerando a documentação

```bash
# Linux / Mac
./docs/arquitetura/scripts/gerar-todos.sh

# Windows
docs\arquitetura\scripts\gerar-todos.bat
```

Documentos gerados em: `{{ config.documentos.output_dir }}/`

---

*Documento gerado automaticamente em {{ config.projeto.data_revisao }}.*
*{{ config.organizacao.fornecedor }} — {{ config.projeto.nome }} v{{ config.projeto.versao }}*
