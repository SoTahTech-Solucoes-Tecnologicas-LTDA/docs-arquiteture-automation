---
title: "{{ config.tipos_documento.arquitetura_funcional.titulo }}"
subtitle: "{{ config.projeto.nome }}"
author: "{{ config.organizacao.fornecedor }}"
date: "{{ config.projeto.data_revisao }}"
lang: pt-BR
---

> **Nível:** Funcional | **Versão:** {{ config.projeto.versao }} | **Data:** {{ config.projeto.data_revisao }}

---

# 1. Introdução

Este documento detalha a **arquitetura funcional** do sistema **{{ config.projeto.nome }}**,
descrevendo os principais fluxos funcionais e como cada funcionalidade é suportada
pela arquitetura do sistema.

{{ config.projeto.descricao }}

---

# 2. Funcionalidades Principais

## 2.1. Geração de Documento Institucional (A1/A2)

**Descrição:** Gera o documento formal para impressão e assinatura.

**Fluxo:**

1. Desenvolvedor preenche `config.yaml` com dados do projeto
2. Executa `gerar-institucional.sh` ou `gerar-institucional.bat`
3. `gerar.py` lê o `config.yaml` e processa o template `institucional.md` via Jinja2
4. Pandoc converte o Markdown renderizado para `.docx` e `.pdf`
5. Arquivos gerados em `{{ config.documentos.output_dir }}/arquitetura-institucional.*`

---

## 2.2. Geração de Documentação para Desenvolvedores

**Descrição:** Gera guia técnico detalhado para a equipe de desenvolvimento.

**Fluxo:**

1. Executa `gerar-dev.sh` ou `gerar-dev.bat`
2. `gerar.py` processa o template `desenvolvedor.md`
3. Gerado em `{{ config.documentos.output_dir }}/arquitetura-desenvolvedor.*`

---

## 2.3. Geração de Compêndio de Infraestrutura

**Descrição:** Gera inventário de ambientes, servidores e acessos.

**Fluxo:**

1. Executa `gerar-infra.sh` ou `gerar-infra.bat`
2. `gerar.py` processa o template `infraestrutura.md`
3. Gerado em `{{ config.documentos.output_dir }}/infraestrutura.*`

---

## 2.4. Geração de Arquitetura Geral

**Descrição:** Gera visão macro com diagramas de integração entre sistemas.

**Fluxo:**

1. Executa `gerar-arquitetura.sh` ou `gerar-arquitetura.bat`
2. `mmdc` converte `.mmd` → `.svg`
3. `gerar.py` processa templates que referenciam os SVGs gerados
4. Gerado em `{{ config.documentos.output_dir }}/arquitetura-geral.*`

---

## 2.5. Geração de Todos os Documentos

**Descrição:** Gera todos os tipos de documento de uma única vez.

**Fluxo:**

1. Executa `gerar-todos.sh` ou `gerar-todos.bat`
2. Itera por todos os tipos definidos em `config.yaml > tipos_documento`
3. Executa o fluxo completo para cada tipo
4. Todos os arquivos gerados em `{{ config.documentos.output_dir }}/`

---

# 3. Configuração Funcional

Todas as funcionalidades são parametrizadas pelo `config.yaml`.
Não há hardcode de valores nos scripts ou templates.

| Parâmetro | Localização | Efeito |
|-----------|------------|--------|
| `projeto.*` | `config.yaml` | Metadados do documento (título, versão, data) |
| `organizacao.*` | `config.yaml` | Fornecedor, cliente, responsáveis |
| `ambientes.*` | `config.yaml` | URLs e servidores por ambiente |
| `componentes[]` | `config.yaml` | Tabela de componentes do sistema |
| `integracoes[]` | `config.yaml` | Tabela de integrações externas |
| `documentos.output_dir` | `config.yaml` | Destino dos arquivos gerados |
| `documentos.pandoc.*` | `config.yaml` | Sumário, numeração, profundidade |
| `tipos_documento.*` | `config.yaml` | Definição de cada tipo de documento |

---

*Documento gerado automaticamente em {{ config.projeto.data_revisao }}.*
*{{ config.organizacao.fornecedor }} — {{ config.projeto.nome }} v{{ config.projeto.versao }}*
