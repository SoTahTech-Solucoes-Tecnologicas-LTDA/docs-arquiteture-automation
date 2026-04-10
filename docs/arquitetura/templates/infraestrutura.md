---
title: "{{ config.tipos_documento.infraestrutura.titulo }}"
subtitle: "{{ config.projeto.nome }}"
author: "{{ config.organizacao.fornecedor }}"
date: "{{ config.projeto.data_revisao }}"
lang: pt-BR
---

> **Classificação:** Infraestrutura | **Versão:** {{ config.projeto.versao }} | **Data:** {{ config.projeto.data_revisao }}

---

# 1. Identificação

| Campo | Valor |
|-------|-------|
| **Projeto** | {{ config.projeto.nome }} |
| **Código** | {{ config.projeto.codigo }} |
| **Fornecedor** | {{ config.organizacao.fornecedor }} |
| **Cliente** | {{ config.organizacao.cliente }} |
| **Data de Revisão** | {{ config.projeto.data_revisao }} |

---

# 2. Diagrama de Infraestrutura

![Infraestrutura e Ambientes](docs/arquitetura/diagramas/infraestrutura.svg)

---

# 3. Inventário de Ambientes

## 3.1 Desenvolvimento ({{ config.ambientes.desenvolvimento.sigla }})

| Campo | Valor |
|-------|-------|
| **Sigla** | {{ config.ambientes.desenvolvimento.sigla }} |
| **URL** | {{ config.ambientes.desenvolvimento.url or '—' }} |
| **Servidor** | {{ config.ambientes.desenvolvimento.servidor or '—' }} |
| **Banco de Dados** | {{ config.ambientes.desenvolvimento.banco_dados or '—' }} |
| **Observações** | {{ config.ambientes.desenvolvimento.observacoes or '—' }} |

## 3.2 Homologação ({{ config.ambientes.homologacao.sigla }})

| Campo | Valor |
|-------|-------|
| **Sigla** | {{ config.ambientes.homologacao.sigla }} |
| **URL** | {{ config.ambientes.homologacao.url or '—' }} |
| **Servidor** | {{ config.ambientes.homologacao.servidor or '—' }} |
| **Banco de Dados** | {{ config.ambientes.homologacao.banco_dados or '—' }} |
| **Observações** | {{ config.ambientes.homologacao.observacoes or '—' }} |

## 3.3 Produção ({{ config.ambientes.producao.sigla }})

| Campo | Valor |
|-------|-------|
| **Sigla** | {{ config.ambientes.producao.sigla }} |
| **URL** | {{ config.ambientes.producao.url or '—' }} |
| **Servidor** | {{ config.ambientes.producao.servidor or '—' }} |
| **Banco de Dados** | {{ config.ambientes.producao.banco_dados or '—' }} |
| **Observações** | {{ config.ambientes.producao.observacoes or '—' }} |

---

# 4. Dependências de Infraestrutura

| Componente | Tipo | Versão Mínima | Obrigatório |
|-----------|------|--------------|-------------|
{% for i in config.integracoes -%}
| {{ i.nome }} | {{ i.tipo }} | {{ i.versao_minima }} | {{ 'Sim' if i.obrigatorio else 'Não' }} |
{% endfor %}

---

# 5. Repositório e Pipeline

| Campo | Valor |
|-------|-------|
| **Tipo de SCM** | {{ config.repositorio.tipo }} |
| **URL** | {{ config.repositorio.url or '—' }} |
| **Branch Principal** | `{{ config.repositorio.branch_principal }}` |
| **Pipeline** | {{ config.repositorio.pipeline_ci or '—' }} |

---

# 6. Resumo Consolidado de Acessos

| Ambiente | URL | Servidor | Banco |
|----------|-----|----------|-------|
| {{ config.ambientes.desenvolvimento.sigla }} | {{ config.ambientes.desenvolvimento.url or '—' }} | {{ config.ambientes.desenvolvimento.servidor or '—' }} | {{ config.ambientes.desenvolvimento.banco_dados or '—' }} |
| {{ config.ambientes.homologacao.sigla }} | {{ config.ambientes.homologacao.url or '—' }} | {{ config.ambientes.homologacao.servidor or '—' }} | {{ config.ambientes.homologacao.banco_dados or '—' }} |
| {{ config.ambientes.producao.sigla }} | {{ config.ambientes.producao.url or '—' }} | {{ config.ambientes.producao.servidor or '—' }} | {{ config.ambientes.producao.banco_dados or '—' }} |

---

*Documento gerado automaticamente em {{ config.projeto.data_revisao }}.*
*{{ config.organizacao.fornecedor }} — {{ config.projeto.nome }} v{{ config.projeto.versao }}*
