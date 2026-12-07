#!/usr/bin/env python3
"""Barra dados pessoais reais antes que entrem no repositório.

Modos:
  hook do Claude Code (sem argumentos): lê o JSON do evento PreToolUse na
  entrada padrão. Write, Edit, MultiEdit e NotebookEdit: confere o texto novo.
  Bash com "git commit": confere as linhas adicionadas no que vai ser
  commitado. Achou algo: sai com 2 e o Claude recebe o motivo.

  --staged: confere as linhas adicionadas no stage do repositório atual.
  Serve de pre-commit do git para commits feitos por pessoas.

  --arquivos A B ...: confere arquivos inteiros. Útil para testar a lista.

O que conta como dado sensível:
  - CPF com dígitos verificadores válidos;
  - número de cartão com 13 a 19 dígitos que passa no Luhn;
  - cada linha das listas locais, que nunca vão para o Git:
      <projeto>/.claude/dados-sensiveis.local.txt
      ~/.claude/dados-sensiveis.txt
    e a variável de ambiente PIPEDEV_DADOS_SENSIVEIS, com os itens separados
    por ";" (para sessões na nuvem, onde o arquivo local não existe).
    Item vazio ou começando com # é ignorado. Linha começando com "re:" é
    uma expressão regular. As outras são texto literal, comparado sem
    diferenciar maiúsculas nem acentos e só como palavra inteira.
"""

import json
import os
import re
import subprocess
import sys
import unicodedata

LISTA_PROJETO = os.path.join(".claude", "dados-sensiveis.local.txt")
LISTA_USUARIO = os.path.join(os.path.expanduser("~"), ".claude", "dados-sensiveis.txt")
VARIAVEL = "PIPEDEV_DADOS_SENSIVEIS"

CPF = re.compile(r"(?<!\d)\d{3}\.\d{3}\.\d{3}-\d{2}(?!\d)")
# Contínuo (13 a 19 dígitos) ou nos formatos impressos 4-4-4-4(+3) e 4-6-5 (Amex).
# Os limites recusam dígito ou hífen colado, para não pegar coordenadas de SVG.
CARTAO = re.compile(
    r"(?<![\d-])(?:\d{13,19}|\d{4}([ -])\d{4}\1\d{4}\1\d{4}(?:\1\d{3})?|\d{4}([ -])\d{6}\2\d{5})(?![\d-])"
)


def sem_acento(texto):
    decomposto = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in decomposto if not unicodedata.combining(c)).lower()


def mascarar(valor):
    valor = valor.strip()
    return (valor[:1] + "***") if valor else "***"


def cpf_valido(texto):
    d = [int(c) for c in texto if c.isdigit()]
    if len(d) != 11 or len(set(d)) == 1:
        return False
    for n in (9, 10):
        soma = sum(d[i] * (n + 1 - i) for i in range(n))
        if (soma * 10) % 11 % 10 != d[n]:
            return False
    return True


def luhn_valido(texto):
    d = [int(c) for c in texto if c.isdigit()]
    if not 13 <= len(d) <= 19 or len(set(d)) == 1:
        return False
    soma = 0
    for i, n in enumerate(reversed(d)):
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        soma += n
    return soma % 10 == 0


def fontes_da_lista(projeto):
    """Devolve (nome da fonte, linhas) das listas locais e da variável de ambiente."""
    fontes = []
    for caminho in (os.path.join(projeto, LISTA_PROJETO), LISTA_USUARIO):
        try:
            with open(caminho, encoding="utf-8") as f:
                fontes.append(("lista local", f.read().splitlines()))
        except OSError:
            continue
    variavel = os.environ.get(VARIAVEL, "")
    if variavel.strip():
        fontes.append((VARIAVEL, variavel.split(";")))
    return fontes


def carregar_lista(projeto):
    regras = []
    for fonte, linhas in fontes_da_lista(projeto):
        for numero, linha in enumerate(linhas, 1):
            linha = linha.strip()
            if not linha or linha.startswith("#"):
                continue
            origem = "%s, item %d" % (fonte, numero)
            if linha.startswith("re:"):
                try:
                    regras.append((re.compile(linha[3:], re.IGNORECASE), origem, False))
                except re.error:
                    print("Aviso: expressão inválida na %s" % origem, file=sys.stderr)
                continue
            literal = sem_acento(linha)
            antes = r"(?<!\w)" if re.match(r"\w", literal) else ""
            depois = r"(?!\w)" if re.search(r"\w$", literal) else ""
            regras.append((re.compile(antes + re.escape(literal) + depois), origem, True))
    return regras


def procurar(texto, regras):
    achados = []
    for m in CPF.finditer(texto):
        if cpf_valido(m.group()):
            achados.append(("CPF", mascarar(m.group())))
    for m in CARTAO.finditer(texto):
        if luhn_valido(m.group()):
            achados.append(("número de cartão", mascarar(m.group())))
    normalizado = sem_acento(texto)
    for regra, origem, usa_normalizado in regras:
        m = regra.search(normalizado if usa_normalizado else texto)
        if m:
            achados.append((origem, mascarar(m.group())))
    return achados


def eh_lista(caminho):
    nome = os.path.basename(caminho)
    return nome in ("dados-sensiveis.local.txt", "dados-sensiveis.txt")


def dentro_do_projeto(caminho, projeto):
    if not caminho:
        return False
    absoluto = os.path.realpath(os.path.join(projeto, caminho))
    raiz = os.path.realpath(projeto)
    if os.path.commonpath([absoluto, raiz]) != raiz:
        return False
    partes = os.path.relpath(absoluto, raiz).split(os.sep)
    return ".git" not in partes


def linhas_adicionadas(projeto, base):
    """Devolve {arquivo: texto adicionado} de um diff do git."""
    try:
        saida = subprocess.run(
            ["git", "-C", projeto, "diff", "-U0", "--no-color", "--no-ext-diff"] + base,
            capture_output=True, text=True, encoding="utf-8", errors="replace", check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return {}
    por_arquivo, atual = {}, None
    for linha in saida.splitlines():
        if linha.startswith("+++ "):
            atual = linha[6:] if linha.startswith("+++ b/") else None
        elif linha.startswith("+") and atual and not eh_lista(atual):
            por_arquivo.setdefault(atual, []).append(linha[1:])
    return {k: "\n".join(v) for k, v in por_arquivo.items()}


def arquivos_novos(projeto):
    """Arquivos ainda não rastreados que um "git add" no mesmo comando incluiria."""
    try:
        saida = subprocess.run(
            ["git", "-C", projeto, "ls-files", "--others", "--exclude-standard"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return {}
    textos = {}
    for arquivo in saida.splitlines():
        if eh_lista(arquivo):
            continue
        try:
            with open(os.path.join(projeto, arquivo), encoding="utf-8", errors="replace") as f:
                textos[arquivo] = f.read()
        except OSError:
            continue
    return textos


def relatar(achados_por_lugar):
    print("Bloqueado: dado pessoal real encontrado. Use dados fictícios.", file=sys.stderr)
    for lugar, achados in achados_por_lugar.items():
        for tipo, amostra in achados:
            print("- %s: %s (%s)" % (lugar, tipo, amostra), file=sys.stderr)
    print("Se for falso positivo, ajuste a lista de dados sensíveis.", file=sys.stderr)


def modo_hook():
    try:
        evento = json.load(sys.stdin)
    except ValueError:
        return 0
    projeto = os.environ.get("CLAUDE_PROJECT_DIR") or evento.get("cwd") or os.getcwd()
    ferramenta = evento.get("tool_name", "")
    entrada = evento.get("tool_input") or {}
    regras = carregar_lista(projeto)
    resultado = {}

    if ferramenta in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        caminho = entrada.get("file_path") or entrada.get("notebook_path") or ""
        if not dentro_do_projeto(caminho, projeto) or eh_lista(caminho):
            return 0
        partes = [entrada.get("content"), entrada.get("new_string"), entrada.get("new_source")]
        partes += [e.get("new_string") for e in entrada.get("edits") or []]
        texto = "\n".join(p for p in partes if isinstance(p, str))
        achados = procurar(texto, regras)
        if achados:
            resultado[os.path.relpath(os.path.join(projeto, caminho), projeto)] = achados

    elif ferramenta == "Bash":
        comando = entrada.get("command") or ""
        if not re.search(r"\bgit\b[^;&|]*\bcommit\b", comando):
            return 0
        tudo = re.search(r"\bcommit\b[^;&|]*(\s-[a-zA-Z]*a[a-zA-Z]*\b|\s--all\b)", comando)
        adiciona = re.search(r"\bgit\b[^;&|]*\badd\b", comando)
        base = ["HEAD"] if (tudo or adiciona) else ["--cached"]
        textos = linhas_adicionadas(projeto, base)
        if adiciona:
            textos.update(arquivos_novos(projeto))
        for arquivo, texto in textos.items():
            achados = procurar(texto, regras)
            if achados:
                resultado[arquivo] = achados

    if resultado:
        relatar(resultado)
        return 2
    return 0


def modo_staged():
    projeto = os.getcwd()
    regras = carregar_lista(projeto)
    resultado = {}
    for arquivo, texto in linhas_adicionadas(projeto, ["--cached"]).items():
        achados = procurar(texto, regras)
        if achados:
            resultado[arquivo] = achados
    if resultado:
        relatar(resultado)
        return 1
    return 0


def modo_arquivos(arquivos):
    regras = carregar_lista(os.getcwd())
    resultado = {}
    for arquivo in arquivos:
        if eh_lista(arquivo):
            continue
        try:
            with open(arquivo, encoding="utf-8", errors="replace") as f:
                achados = procurar(f.read(), regras)
        except OSError:
            continue
        if achados:
            resultado[arquivo] = achados
    if resultado:
        relatar(resultado)
        return 1
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--staged":
        sys.exit(modo_staged())
    if len(sys.argv) > 1 and sys.argv[1] == "--arquivos":
        sys.exit(modo_arquivos(sys.argv[2:]))
    sys.exit(modo_hook())
