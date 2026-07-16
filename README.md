# MVP - Gestão de clínica infantil de fisioterapia

Este é um protótipo inicial para aprender desenvolvimento Python com uma aplicação prática.

## Funcionalidades do MVP
- cadastro de profissionais
- cadastro de pacientes
- agendamento de sessões
- visão geral com quantidade de cadastros e sessões

## Como executar
1. Abra o terminal na pasta do projeto.
2. Crie um ambiente virtual e ative:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. Instale as dependências:

```powershell
pip install -r requirements.txt
```

4. Execute o aplicativo:

```powershell
python -m streamlit run app.py
```

5. Abra no navegador:

- http://localhost:8501

## Instalar no notebook de casa
Sim, este `README.md` vai ajudar você a configurar o projeto em outro computador. Basta copiar o projeto para o notebook, abrir o terminal na pasta do projeto e seguir os mesmos comandos acima.

Se o PowerShell bloquear a ativação da venv, rode:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Depois, repita o passo de ativar a venv e instalar dependências.

## Próximo passo
Expandir para autenticação, permissões e histórico de atendimentos.
