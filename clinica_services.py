"""
Serviços de acesso a dados para o MVP da clínica.

Este módulo centraliza operações com o banco SQLite para que a
aplicação (`app.py`) fique mais simples e testável. Mantemos funções
pequenas e com responsabilidade única: conectar, inicializar o DB e
listar/contar registros.

Comentários e tipos ajudam no aprendizado — leia cada função e aponte
se quiser que eu explique linha a linha.
"""

import sqlite3
from pathlib import Path
from typing import Optional


def get_connection(db_path: Optional[Path | str] = None):
        """Retorna uma conexão SQLite configurada.

        Parâmetros
        - db_path: caminho para o arquivo de banco (Path ou str). Se None,
            usa o arquivo `clinica_fisioterapia.db` no diretório do projeto.

        Retorna
        - objeto `sqlite3.Connection` com `row_factory` setado para
            `sqlite3.Row` (permite acessar colunas por nome).
        """
        target = Path(db_path) if db_path is not None else Path(__file__).resolve().parent / "clinica_fisioterapia.db"
        conn = sqlite3.connect(target)
        conn.row_factory = sqlite3.Row
        return conn


def init_db(db_path: Optional[Path | str] = None):
    # Cria as tabelas básicas do sistema se ainda não existirem.
    # Chamamos get_connection com o db_path recebido para facilitar
    # testes (podemos passar um arquivo temporário em testes).
    conn = get_connection(db_path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS profissionais (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            especialidade TEXT,
            crm TEXT
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS pacientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER,
            responsavel TEXT,
            celular TEXT
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS agendamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            profissional_id INTEGER NOT NULL,
            paciente_id INTEGER NOT NULL,
            data TEXT NOT NULL,
            horario TEXT NOT NULL,
            observacao TEXT
        )
        """
    )
    conn.commit()
    conn.close()


def contar_registros(db_path: Optional[Path | str] = None):
    """Retorna tupla (profissionais, pacientes, agendamentos).

    Usado pelo dashboard para mostrar métricas rápidas.
    """
    conn = get_connection(db_path)
    profissionais = conn.execute("SELECT COUNT(*) AS total FROM profissionais").fetchone()["total"]
    pacientes = conn.execute("SELECT COUNT(*) AS total FROM pacientes").fetchone()["total"]
    agendamentos = conn.execute("SELECT COUNT(*) AS total FROM agendamentos").fetchone()["total"]
    conn.close()
    return profissionais, pacientes, agendamentos


def listar_profissionais(db_path: Optional[Path | str] = None):
    """Retorna lista de profissionais ordenada por nome.

    Retorna objetos do tipo `sqlite3.Row`, que podem ser acessados por
    índice numérico ou por nome: `row['nome']`.
    """
    conn = get_connection(db_path)
    dados = conn.execute("SELECT id, nome, especialidade FROM profissionais ORDER BY nome").fetchall()
    conn.close()
    return dados


def listar_pacientes(db_path: Optional[Path | str] = None):
    """Retorna lista de pacientes (id, nome, responsável)."""
    conn = get_connection(db_path)
    dados = conn.execute("SELECT id, nome, responsavel FROM pacientes ORDER BY nome").fetchall()
    conn.close()
    return dados


def listar_agendamentos(db_path: Optional[Path | str] = None, data: Optional[str] = None):
    """Retorna agendamentos, com join para mostrar nomes legíveis.

    - Se `data` for informada (string 'YYYY-MM-DD'), filtra por essa data.
    - Ordena por data e horário.

    Retorna lista de `sqlite3.Row` com colunas: id, data, horario,
    observacao, nome_profissional, nome_paciente.
    """
    conn = get_connection(db_path)
    query = """
        SELECT a.id, a.data, a.horario, a.observacao,
               p.nome AS nome_profissional,
               c.nome AS nome_paciente
        FROM agendamentos a
        JOIN profissionais p ON p.id = a.profissional_id
        JOIN pacientes c ON c.id = a.paciente_id
    """
    params = []
    if data:
        query += " WHERE a.data = ?"
        params.append(data)
    query += " ORDER BY a.data, a.horario"
    dados = conn.execute(query, params).fetchall()
    conn.close()
    return dados
