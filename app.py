from pathlib import Path
import streamlit as st

from clinica_services import (
    get_connection,
    init_db,
    contar_registros,
    listar_profissionais,
    listar_pacientes,
    listar_agendamentos,
)

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "clinica_fisioterapia.db"


# Configurações básicas do Streamlit
st.set_page_config(page_title="Clínica Fisioterapia MVP", layout="wide")
st.title("MVP - Gestão de Clínica Infantil de Fisioterapia")

"""Inicialização e fluxo principal da aplicação.

Este arquivo contém a interface criada com Streamlit. A ideia é
manter aqui apenas a camada de apresentação — toda a lógica de dados
fica em `clinica_services.py`.
"""

init_db(DB_PATH)

# Obtemos métricas para o dashboard
profissionais, pacientes, agendamentos = contar_registros(DB_PATH)

col1, col2, col3 = st.columns(3)
col1.metric("Profissionais", profissionais)
col2.metric("Pacientes", pacientes)
col3.metric("Agendamentos", agendamentos)

st.markdown("---")

with st.expander("Cadastrar profissional", expanded=True):
    with st.form("form_profissional"):
        nome = st.text_input("Nome")
        especialidade = st.text_input("Especialidade")
        crm = st.text_input("CRM")
        enviado = st.form_submit_button("Salvar profissional")
        if enviado:
            # Validação mínima: nome é obrigatório
            if nome:
                # Inserção direta no banco. Em projetos maiores, movemos
                # essa lógica para `clinica_services` (serviço de criação).
                conn = get_connection(DB_PATH)
                conn.execute(
                    "INSERT INTO profissionais (nome, especialidade, crm) VALUES (?, ?, ?)",
                    (nome, especialidade, crm)
                )
                conn.commit()
                conn.close()
                st.success("Profissional cadastrado com sucesso.")
                st.rerun()
            else:
                st.warning("Informe pelo menos o nome do profissional.")

with st.expander("Cadastrar paciente", expanded=True):
    with st.form("form_paciente"):
        nome_paciente = st.text_input("Nome do paciente")
        idade = st.number_input("Idade", min_value=0, max_value=18)
        responsavel = st.text_input("Responsável")
        celular = st.text_input("Celular")
        enviado = st.form_submit_button("Salvar paciente")
        if enviado:
            # Validação mínima: nome do paciente obrigatório
            if nome_paciente:
                conn = get_connection(DB_PATH)
                conn.execute(
                    "INSERT INTO pacientes (nome, idade, responsavel, celular) VALUES (?, ?, ?, ?)",
                    (nome_paciente, idade, responsavel, celular)
                )
                conn.commit()
                conn.close()
                st.success("Paciente cadastrado com sucesso.")
                st.rerun()
            else:
                st.warning("Informe o nome do paciente.")

with st.expander("Agendar sessão", expanded=True):
    profissionais_list = listar_profissionais(DB_PATH)
    pacientes_list = listar_pacientes(DB_PATH)

    if profissionais_list and pacientes_list:
        with st.form("form_agendamento"):
            profissional_id = st.selectbox(
                "Profissional",
                options=[item["id"] for item in profissionais_list],
                format_func=lambda x: next(item["nome"] for item in profissionais_list if item["id"] == x),
            )
            paciente_id = st.selectbox(
                "Paciente",
                options=[item["id"] for item in pacientes_list],
                format_func=lambda x: next(item["nome"] for item in pacientes_list if item["id"] == x),
            )
            data = st.date_input("Data")
            horario = st.time_input("Horário")
            observacao = st.text_area("Observação")
            enviado = st.form_submit_button("Salvar agendamento")
            if enviado:
                # Aqui também gravamos diretamente. Em refatorações
                # futuras, moveremos para um serviço que trate conflitos
                # de horário, regras de negócio, notificações, etc.
                conn = get_connection(DB_PATH)
                conn.execute(
                    "INSERT INTO agendamentos (profissional_id, paciente_id, data, horario, observacao) VALUES (?, ?, ?, ?, ?)",
                    (profissional_id, paciente_id, str(data), str(horario), observacao),
                )
                conn.commit()
                conn.close()
                st.success("Agendamento salvo.")
                st.rerun()
    else:
        st.info("Cadastre pelo menos um profissional e um paciente antes de agendar.")

st.markdown("---")
st.subheader("Agenda")

filtro_data = st.date_input("Filtrar por data", value=None)
if filtro_data:
    agendamentos_filtrados = listar_agendamentos(DB_PATH, data=filtro_data.strftime("%Y-%m-%d"))
else:
    agendamentos_filtrados = listar_agendamentos(DB_PATH)

if agendamentos_filtrados:
    tabela = [
        {
            "Data": item["data"],
            "Horário": item["horario"],
            "Profissional": item["nome_profissional"],
            "Paciente": item["nome_paciente"],
            "Observação": item["observacao"],
        }
        for item in agendamentos_filtrados
    ]
    # Exibimos uma tabela simples; para produção, podemos usar
    # componentes mais ricos ou uma paginação.
    st.table(tabela)
else:
    st.info("Nenhum agendamento encontrado para a seleção atual.")

st.markdown("---")
st.subheader("Próximo passo")
st.info("A próxima evolução será incluir autenticação, perfis de usuário e histórico de atendimentos.")
