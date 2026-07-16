import tempfile
import unittest
from pathlib import Path

from clinica_services import init_db, get_connection, listar_agendamentos


class ClinicaServicesTests(unittest.TestCase):
    def setUp(self):
        self.temp_db = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        self.temp_db.close()
        self.db_path = Path(self.temp_db.name)

    def tearDown(self):
        self.db_path.unlink(missing_ok=True)

    def test_listar_agendamentos_retorna_dados_joined(self):
        init_db(self.db_path)

        conn = get_connection(self.db_path)
        conn.execute(
            "INSERT INTO profissionais (nome, especialidade, crm) VALUES (?, ?, ?)",
            ("Dra. Ana", "Fisioterapia infantil", "CRM-123"),
        )
        conn.execute(
            "INSERT INTO pacientes (nome, idade, responsavel, celular) VALUES (?, ?, ?, ?)",
            ("Bia", 7, "Marcos", "11999999999"),
        )
        conn.execute(
            "INSERT INTO agendamentos (profissional_id, paciente_id, data, horario, observacao) VALUES (?, ?, ?, ?, ?)",
            (1, 1, "2026-07-16", "09:00", "Avaliação inicial"),
        )
        conn.commit()
        conn.close()

        agendamentos = listar_agendamentos(self.db_path, data="2026-07-16")

        self.assertEqual(len(agendamentos), 1)
        self.assertEqual(agendamentos[0]["nome_profissional"], "Dra. Ana")
        self.assertEqual(agendamentos[0]["nome_paciente"], "Bia")
        self.assertEqual(agendamentos[0]["observacao"], "Avaliação inicial")


if __name__ == "__main__":
    unittest.main()
