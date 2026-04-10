---
title: "{{ config.tipos_documento.arquitetura_modular.titulo }}"
subtitle: "{{ config.projeto.nome }}"
author: "{{ config.organizacao.fornecedor }}"
date: "{{ config.projeto.data_revisao }}"
lang: pt-BR
---

> **Nível:** Modular | **Versão:** {{ config.projeto.versao }} | **Data:** {{ config.projeto.data_revisao }}

---

# 1. Introdução

Este documento detalha a **arquitetura modular** do sistema **{{ config.projeto.nome }}**,
descrevendo cada módulo, suas responsabilidades e como se relacionam entre si.

---

# 2. Diagrama Modular

O diagrama abaixo representa os módulos do sistema e suas interdependências.

![Arquitetura Modular](docs/arquitetura/diagramas/arquitetura-modular.svg)

---

# 3. Detalhamento dos Módulos

{% for c in config.componentes %}
## 3.{{ loop.index }}. Módulo: {{ c.nome }}

| Campo | Valor |
|-------|-------|
| **Tipo** | {{ c.tipo }} |
| **Tecnologia** | {{ c.tecnologia }} |
| **Responsabilidade** | {{ c.descricao }} |

{% endfor %}

---

# 4. Matriz de Dependências

A tabela abaixo descreve as dependências entre os módulos:

| Módulo | Depende de | Tipo de Dependência |
|--------|-----------|---------------------|
| gerar.py | config.yaml | Leitura de configuração |
| gerar.py | Templates Markdown | Processamento Jinja2 |
| gerar.py | Mermaid CLI | Renderização de diagramas |
| gerar.py | Pandoc | Conversão de documentos |
| Scripts .sh/.bat | gerar.py | Chamada de execução |
| Templates Markdown | config.yaml | Variáveis de template |
| Diagramas Mermaid | Mermaid CLI | Conversão para SVG |

---

# 5. Interfaces entre Módulos

| Interface | Origem | Destino | Formato | Descrição |
|-----------|--------|---------|---------|-----------|
| Configuração | config.yaml | gerar.py | YAML | Todas as variáveis do projeto |
| Template Renderizado | Templates | gerar.py | Markdown | Markdown com variáveis substituídas |
| Imagens | Mermaid CLI | gerar.py | SVG | Diagramas renderizados |
| Documentos | gerar.py | docs/outputs/ | DOCX/PDF | Documentos finais gerados |

---

*Documento gerado automaticamente em {{ config.projeto.data_revisao }}.*
*{{ config.organizacao.fornecedor }} — {{ config.projeto.nome }} v{{ config.projeto.versao }}*
