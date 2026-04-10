#!/usr/bin/env python3
"""
gerar.py — Motor de Geração de Documentação Arquitetural
=========================================================
Lê o config.yaml, processa templates Jinja2, converte diagramas
Mermaid para SVG e chama o Pandoc para gerar DOCX e PDF.

Uso:
    python docs/arquitetura/scripts/gerar.py --tipo institucional
    python docs/arquitetura/scripts/gerar.py --tipo desenvolvedor
    python docs/arquitetura/scripts/gerar.py --tipo infraestrutura
    python docs/arquitetura/scripts/gerar.py --tipo arquitetura_geral
    python docs/arquitetura/scripts/gerar.py --tipo arquitetura_modular
    python docs/arquitetura/scripts/gerar.py --tipo arquitetura_funcional
    python docs/arquitetura/scripts/gerar.py --tipo todos

Execute sempre a partir da raiz do projeto.
"""

import argparse
import os
import subprocess
import sys
import shutil
from pathlib import Path

# Força UTF-8 no stdout/stderr para suporte a emojis no Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

# ---------------------------------------------------------------------------
# Verificação de dependências Python
# ---------------------------------------------------------------------------
def verificar_dependencias_python():
    faltando = []
    try:
        import yaml  # noqa: F401
    except ImportError:
        faltando.append("pyyaml")
    try:
        import jinja2  # noqa: F401
    except ImportError:
        faltando.append("jinja2")

    if faltando:
        print("❌ Dependências Python ausentes:")
        for dep in faltando:
            print(f"   pip install {dep}")
        print("\nInstale todas de uma vez:")
        print("   pip install " + " ".join(faltando))
        sys.exit(1)


verificar_dependencias_python()

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined


# ---------------------------------------------------------------------------
# Constantes de caminho (relativas à raiz do projeto)
# ---------------------------------------------------------------------------
CONFIG_PATH = Path("docs/arquitetura/config.yaml")
DIAGRAMAS_DIR = Path("docs/arquitetura/diagramas")
TEMP_DIR = Path("docs/arquitetura/.tmp")

ROOT_DIR = Path(__file__).resolve().parent
# ROOT_DIR = BASE_DIR.parent  # ou .parent.parent

# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------
def log(msg: str):
    print(f"  {msg}")


def log_section(titulo: str):
    largura = 60
    print("\n" + "=" * largura)
    print(f"  {titulo}")
    print("=" * largura)


# ---------------------------------------------------------------------------
# Leitura do config.yaml
# ---------------------------------------------------------------------------
def carregar_config() -> dict:
    if not CONFIG_PATH.exists():
        print(f"❌ Arquivo de configuração não encontrado: {CONFIG_PATH}")
        print("   Execute a partir da raiz do projeto.")
        sys.exit(1)

    with open(CONFIG_PATH, encoding="utf-8") as f:
        config = yaml.safe_load(f)

    log(f"✔ config.yaml carregado: {CONFIG_PATH}")
    return config


# ---------------------------------------------------------------------------
# Renderização de Diagramas Mermaid
# ---------------------------------------------------------------------------
def renderizar_diagramas():
    """
    Converte todos os arquivos .mmd da pasta diagramas/ para .svg.
    Requer mmdc (Mermaid CLI) instalado: npm install -g @mermaid-js/mermaid-cli
    """
    if not DIAGRAMAS_DIR.exists():
        log(f"⚠ Pasta de diagramas não encontrada: {DIAGRAMAS_DIR} — pulando")
        return

    arquivos_mmd = list(DIAGRAMAS_DIR.glob("*.mmd"))
    if not arquivos_mmd:
        log("⚠ Nenhum arquivo .mmd encontrado — pulando diagramas")
        return

    # Verifica se mmdc está disponível
    mmdc_disponivel = shutil.which("mmdc") is not None
    if not mmdc_disponivel:
        log("⚠ mmdc não encontrado. Instale: npm install -g @mermaid-js/mermaid-cli")
        log("  Diagramas serão ignorados na geração dos documentos.")
        return

    for mmd_file in arquivos_mmd:
        svg_file = mmd_file.with_suffix(".svg")
        log(f"  🖼  {mmd_file.name} → {svg_file.name}")
        # Erro solucionado: usar "npx.cmd" - Histórico em memory.md 10/04/26
        resultado = subprocess.run(
            ["npx.cmd","mmdc", "-i", str(mmd_file), "-o",str(svg_file)],
            cwd=ROOT_DIR,
            capture_output=True,
            text=True,
        )
        if resultado.returncode != 0:
            log(f"  ❌ Erro ao converter {mmd_file.name}:")
            log(f"     {resultado.stderr.strip()}")
        else:
            log(f"  ✔  {svg_file.name} gerado")


# ---------------------------------------------------------------------------
# Renderização de Template Jinja2
# ---------------------------------------------------------------------------
def renderizar_template(template_path: str, config: dict) -> str:
    """Processa um template Markdown com Jinja2 e retorna o conteúdo renderizado."""
    template_file = Path(template_path)
    if not template_file.exists():
        raise FileNotFoundError(f"Template não encontrado: {template_path}")

    env = Environment(
        loader=FileSystemLoader(str(template_file.parent)),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
    )

    template = env.get_template(template_file.name)
    return template.render(config=config)


# ---------------------------------------------------------------------------
# Geração via Pandoc
# ---------------------------------------------------------------------------
def gerar_com_pandoc(md_path: Path, output_path: Path, config: dict):
    """Chama o Pandoc para converter Markdown em DOCX ou PDF."""
    pandoc_config = config.get("documentos", {}).get("pandoc", {})
    template_docx = config.get("documentos", {}).get("template_docx", "")
    suffix = output_path.suffix.lower()

    if not shutil.which("pandoc"):
        log("❌ Pandoc não encontrado. Instale em: https://pandoc.org/installing.html")
        return False

    cmd = [
        "pandoc",
        str(md_path),
        "-o", str(output_path),
        "--from", "markdown",
    ]

    # Sumário automático
    if pandoc_config.get("toc", True):
        cmd.append("--toc")
        depth = pandoc_config.get("toc_depth", 3)
        cmd.append(f"--toc-depth={depth}")

    # Numeração de seções
    if pandoc_config.get("numero_secoes", True):
        cmd.append("--number-sections")

    # Template Word (apenas para DOCX)
    if suffix == ".docx" and template_docx:
        template_path = Path(template_docx)
        if template_path.exists():
            cmd.extend(["--reference-doc", str(template_path)])
        else:
            log(f"  ⚠  template.docx não encontrado em {template_docx} — usando padrão")

    resultado = subprocess.run(cmd, capture_output=True, text=True)

    if resultado.returncode != 0:
        log(f"  ❌ Erro Pandoc ({suffix}):")
        log(f"     {resultado.stderr.strip()}")
        return False

    return True


# ---------------------------------------------------------------------------
# Geração de um único documento
# ---------------------------------------------------------------------------
def gerar_documento(tipo: str, config: dict):
    tipos = config.get("tipos_documento", {})

    if tipo not in tipos:
        print(f"❌ Tipo de documento desconhecido: '{tipo}'")
        print(f"   Tipos disponíveis: {', '.join(tipos.keys())}")
        sys.exit(1)

    tipo_config = tipos[tipo]
    titulo = tipo_config.get("titulo", tipo)
    template_path = tipo_config.get("template")
    output_name = tipo_config.get("output", tipo)
    output_dir = Path(config.get("documentos", {}).get("output_dir", "docs/outputs"))
    formatos = config.get("documentos", {}).get("formatos", ["docx", "pdf"])

    log_section(f"Gerando: {titulo}")

    # Cria diretórios necessários
    output_dir.mkdir(parents=True, exist_ok=True)
    TEMP_DIR.mkdir(parents=True, exist_ok=True)

    # Renderiza o template Jinja2
    log(f"📝 Template: {template_path}")
    try:
        conteudo_md = renderizar_template(template_path, config)
    except FileNotFoundError as e:
        log(f"❌ {e}")
        return
    except Exception as e:
        log(f"❌ Erro no template Jinja2: {e}")
        return

    # Grava o Markdown renderizado em arquivo temporário
    temp_md = TEMP_DIR / f"{output_name}.md"
    temp_md.write_text(conteudo_md, encoding="utf-8")
    log(f"✔  Markdown renderizado: {temp_md}")

    # Gera cada formato de saída
    for formato in formatos:
        output_file = output_dir / f"{output_name}.{formato}"
        log(f"📄 Gerando {formato.upper()}: {output_file}")
        sucesso = gerar_com_pandoc(temp_md, output_file, config)
        if sucesso:
            log(f"✔  {output_file}")
        else:
            log(f"✘  Falha ao gerar {output_file}")

def executar(tipo: str, sem_diagramas: bool = False):
    print("\n" + "=" * 60)
    print("  Gerador de Documentação Arquitetural")
    print("  Lendo: docs/arquitetura/config.yaml")
    print("=" * 60)

    if not CONFIG_PATH.exists():
        print(f"\n❌ Execute a partir da raiz do projeto.")
        sys.exit(1)

    config = carregar_config()

    if not sem_diagramas:
        log_section("Renderizando Diagramas Mermaid")
        renderizar_diagramas()

    if tipo == "todos":
        tipos = config.get("tipos_documento", {}).keys()
        for t in tipos:
            gerar_documento(t, config)
    else:
        gerar_documento(tipo, config)

    if TEMP_DIR.exists():
        shutil.rmtree(TEMP_DIR)

    output_dir = Path(config.get("documentos", {}).get("output_dir", "docs/outputs"))
    print(f"\n✅ Concluído! Documentos gerados em: {output_dir}/\n")

# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def main(args_list=None):
    parser = argparse.ArgumentParser(
        description="Gerador de Documentação Arquitetural — lê config.yaml e gera DOCX/PDF"
    )
    parser.add_argument(
        "--tipo",
        required=True,
        help=(
            "Tipo de documento a gerar. Opções: institucional, desenvolvedor, "
            "infraestrutura, arquitetura_geral, arquitetura_modular, "
            "arquitetura_funcional, todos"
        ),
    )
    parser.add_argument(
        "--sem-diagramas",
        action="store_true",
        help="Pula a renderização dos diagramas Mermaid",
    )
    if args_list:
        args = parser.parse_args(args_list)
    else:
        args = parser.parse_args()

    print("\n" + "=" * 60)
    print("  Gerador de Documentação Arquitetural")
    print("  Lendo: docs/arquitetura/config.yaml")
    print("=" * 60)

    # Garante que está rodando da raiz do projeto
    if not CONFIG_PATH.exists():
        print(f"\n❌ Execute a partir da raiz do projeto.")
        print(f"   config.yaml esperado em: {CONFIG_PATH.resolve()}")
        sys.exit(1)

    config = carregar_config()

    # Renderiza diagramas Mermaid (a menos que seja pulado)
    if not args.sem_diagramas:
        log_section("Renderizando Diagramas Mermaid")
        renderizar_diagramas()

    # Gera documentos
    if args.tipo == "todos":
        tipos = config.get("tipos_documento", {}).keys()
        for tipo in tipos:
            gerar_documento(tipo, config)
    else:
        gerar_documento(args.tipo, config)

    # Limpa arquivos temporários
    if TEMP_DIR.exists():
        shutil.rmtree(TEMP_DIR)

    output_dir = Path(config.get("documentos", {}).get("output_dir", "docs/outputs"))
    print(f"\n✅ Concluído! Documentos gerados em: {output_dir}/\n")


if __name__ == "__main__":
    main(["--tipo", "todos"])
