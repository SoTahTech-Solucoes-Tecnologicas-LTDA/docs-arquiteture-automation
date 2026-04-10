---
title: "{{ config.tipos_documento.arquitetura_geral.titulo }}"
subtitle: "{{ config.projeto.nome }}"
author: "{{ config.organizacao.fornecedor }}"
date: "{{ config.projeto.data_revisao }}"
lang: pt-BR
---

> **Nível:** Sistêmico / Macro | **Versão:** {{ config.projeto.versao }} | **Data:** {{ config.projeto.data_revisao }}

---

# 1. Introdução

Este documento apresenta a **arquitetura geral** do sistema **{{ config.projeto.nome }}**,
fornecendo uma visão macro das integrações, componentes principais e fluxo de dados.

{{ config.projeto.descricao }}

---

# 2. Visão Sistêmica

O diagrama abaixo representa a arquitetura completa do sistema, incluindo
todos os componentes e suas interações.

![Arquitetura Geral do Sistema](docs/arquitetura/diagramas/arquitetura-geral.svg)

---

# 3. Componentes Principais

A tabela abaixo descreve todos os componentes que compõem o sistema.

| # | Componente | Tipo | Tecnologia | Responsabilidade |
|---|-----------|------|-----------|-----------------|
{% for c in config.componentes -%}
| {{ loop.index }} | **{{ c.nome }}** | {{ c.tipo }} | {{ c.tecnologia }} | {{ c.descricao }} |
{% endfor %}

---

# 4. Integrações com Sistemas Externos

O sistema se comunica com os seguintes serviços e sistemas externos:

| # | Sistema | Tipo | Protocolo/Versão | Descrição |
|---|---------|------|-----------------|-----------|
{% for i in config.integracoes -%}
| {{ loop.index }} | **{{ i.nome }}** | {{ i.tipo }} | v{{ i.versao_minima }} | {{ i.descricao }} |
{% endfor %}

---

# 5. Fluxo de Dados Geral

O fluxo de informações no sistema segue a sequência:

1. **Configuração**: Todas as variáveis do projeto são centralizadas em `config.yaml`
2. **Templates**: Os templates Markdown são processados com os dados do `config.yaml` via Jinja2
3. **Diagramas**: Arquivos Mermaid (`.mmd`) são convertidos para SVG pelo `mmdc`
4. **Geração**: O `gerar.py` orquestra a renderização e chama o Pandoc
5. **Saída**: Documentos DOCX e PDF são gerados em `{{ config.documentos.output_dir }}/`

---

# 6. Decisões Arquiteturais

| Decisão | Justificativa |
|---------|--------------|
| Markdown como fonte | Permite versionamento via Git (Docs as Code) |
| YAML para configuração | Formato legível, estruturado e amplamente suportado |
| Jinja2 para templates | Motor de template maduro, sintaxe clara |
| Pandoc para conversão | Ferramenta padrão da indústria para documentação técnica |
| Mermaid para diagramas | Diagramas como código — versionáveis e difáveis no Git |

---

*Documento gerado automaticamente em {{ config.projeto.data_revisao }}.*
*{{ config.organizacao.fornecedor }} — {{ config.projeto.nome }} v{{ config.projeto.versao }}*
