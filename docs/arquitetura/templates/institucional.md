---
title: "{{ config.tipos_documento.institucional.titulo }}"
subtitle: "{{ config.projeto.nome }}"
author: "{{ config.organizacao.fornecedor }}"
date: "{{ config.projeto.data_revisao }}"
lang: pt-BR
---

\newpage

# Controle de Versão

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| {{ config.projeto.versao }} | {{ config.projeto.data_revisao }} | {{ config.organizacao.fornecedor }} | Versão inicial |

\newpage

# 1. Identificação do Projeto

| Campo | Valor |
|-------|-------|
| **Nome do Projeto** | {{ config.projeto.nome }} |
| **Código** | {{ config.projeto.codigo }} |
| **Sigla** | {{ config.projeto.sigla }} |
| **Versão do Documento** | {{ config.projeto.versao }} |
| **Data de Criação** | {{ config.projeto.data_criacao }} |
| **Data de Revisão** | {{ config.projeto.data_revisao }} |
| **Fornecedor** | {{ config.organizacao.fornecedor }} |
| **Cliente** | {{ config.organizacao.cliente }} |
| **Departamento** | {{ config.organizacao.departamento }} |
| **Responsável Técnico** | {{ config.organizacao.responsavel_tecnico }} |
| **Responsável pela Aprovação** | {{ config.organizacao.responsavel_aprovacao }} |

---

# 2. Objetivo do Documento

Este documento descreve a arquitetura do sistema **{{ config.projeto.nome }}**,
produzido por **{{ config.organizacao.fornecedor }}** para **{{ config.organizacao.cliente }}**.

{{ config.projeto.descricao }}

O presente documento tem como finalidade formalizar a arquitetura adotada, servindo de base
para aprovação, auditoria e rastreabilidade do projeto.

---

# 3. Equipe Responsável

| Nome | Papel | Contato |
|------|-------|---------|
{% for membro in config.equipe -%}
| {{ membro.nome or '—' }} | {{ membro.papel }} | {{ membro.contato or '—' }} |
{% endfor %}

---

# 4. Visão Geral do Sistema

{{ config.projeto.descricao }}

## 4.1 Arquitetura Geral

![Arquitetura Geral do Sistema](docs/arquitetura/diagramas/arquitetura-geral.svg)

---

# 5. Componentes do Sistema

| Componente | Tipo | Tecnologia | Descrição |
|------------|------|-----------|-----------|
{% for c in config.componentes -%}
| **{{ c.nome }}** | {{ c.tipo }} | {{ c.tecnologia }} | {{ c.descricao }} |
{% endfor %}

---

# 6. Integrações e Dependências

| Integração | Tipo | Versão Mínima | Descrição |
|-----------|------|--------------|-----------|
{% for i in config.integracoes -%}
| **{{ i.nome }}** | {{ i.tipo }} | {{ i.versao_minima }} | {{ i.descricao }} |
{% endfor %}

---

# 7. Ambientes

## 7.1 Desenvolvimento (DSV)

| Campo | Valor |
|-------|-------|
| **URL** | {{ config.ambientes.desenvolvimento.url or '—' }} |
| **Servidor** | {{ config.ambientes.desenvolvimento.servidor or '—' }} |
| **Banco de Dados** | {{ config.ambientes.desenvolvimento.banco_dados or '—' }} |

## 7.2 Homologação (HML)

| Campo | Valor |
|-------|-------|
| **URL** | {{ config.ambientes.homologacao.url or '—' }} |
| **Servidor** | {{ config.ambientes.homologacao.servidor or '—' }} |
| **Banco de Dados** | {{ config.ambientes.homologacao.banco_dados or '—' }} |

## 7.3 Produção (PRD)

| Campo | Valor |
|-------|-------|
| **URL** | {{ config.ambientes.producao.url or '—' }} |
| **Servidor** | {{ config.ambientes.producao.servidor or '—' }} |
| **Banco de Dados** | {{ config.ambientes.producao.banco_dados or '—' }} |

---

# 8. Repositório

| Campo | Valor |
|-------|-------|
| **Tipo** | {{ config.repositorio.tipo }} |
| **URL** | {{ config.repositorio.url or '—' }} |
| **Branch Principal** | {{ config.repositorio.branch_principal }} |
| **Pipeline CI/CD** | {{ config.repositorio.pipeline_ci or '—' }} |

---

\newpage

# 9. Aprovações e Assinaturas

Este documento foi elaborado por **{{ config.organizacao.fornecedor }}** e submetido à aprovação
de **{{ config.organizacao.cliente }}**.

&nbsp;

**{{ config.organizacao.fornecedor }}**

Responsável Técnico: _______________________________________________

Nome: _____________________________________________________________

Data: _____________________________________________________________

&nbsp;

---

&nbsp;

**{{ config.organizacao.cliente }}**

Responsável pela Aprovação: ________________________________________

Nome: _____________________________________________________________

Cargo: ____________________________________________________________

Data: _____________________________________________________________

&nbsp;

---

*Documento gerado automaticamente em {{ config.projeto.data_revisao }} por {{ config.organizacao.fornecedor }}.*
*Versão: {{ config.projeto.versao }}*
