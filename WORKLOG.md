# WORKLOG - Projeto Clínica de Fisioterapia

## Estado atual

- aplicativo Streamlit funcional em `app.py`
- banco local SQLite configurado em `clinica_fisioterapia.db`
- camada de dados separada em `clinica_services.py`
- testes básicos criados em `tests/test_clinica_services.py`
- ambiente virtual configurado e dependência `streamlit` instalada
- `requirements.txt` criado com dependências do projeto
- `.gitignore` atualizado para ignorar `.venv/`, `*.db` e arquivos temporários
- repositório Git local inicializado e commit inicial feito
- repositório enviado para o GitHub: `https://github.com/carlosbeto/app_clinica`

## O que falta

- explicar em detalhes `clinica_services.py` e a estrutura do banco de dados
- planejar e implementar autenticação de usuários
- adicionar perfis e níveis de acesso (admin, fisioterapeuta, responsável)
- melhorar a interface, adicionar edição/exclusão e histórico completo
- adicionar testes de integração e, no futuro, CI/CD pelo GitHub Actions

## Como retomar no notebook de casa

1. Clone o repositório:
   ```powershell
   git clone https://github.com/carlosbeto/app_clinica.git
   cd app_clinica
   ```

2. Crie e ative o ambiente virtual:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Instale as dependências:
   ```powershell
   pip install -r requirements.txt
   ```

4. Rode o app:
   ```powershell
   python -m streamlit run app.py
   ```

5. Abra no navegador:
   - http://localhost:8501

## Observações

- o histórico desta conversa não fica armazenado no GitHub. Este arquivo serve como resumo do que já foi feito.
- quando retomar, o próximo passo lógico é explicar `clinica_services.py` e planejar a autenticação.
- se quiser, posso depois adicionar um `GIT_GUIDE.md` separado com passos de Git/GitHub e de clonagem.

---

*Data: 2026-07-16*
