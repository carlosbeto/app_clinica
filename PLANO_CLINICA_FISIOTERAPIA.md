# Plano do projeto: app de gestão para clínica infantil de fisioterapia

## Objetivo
Criar um sistema simples, mas útil, para aprender desenvolvimento Python com foco em:
- cadastro de profissionais
- cadastro de pacientes
- agenda de atendimentos
- histórico de sessões
- acesso por perfil (profissional, responsável, administração)

## Versão inicial (MVP)
1. Cadastro de profissionais
2. Cadastro de pacientes
3. Cadastro de agendamentos
4. Visualização da agenda por data
5. Registro de observações básicas do atendimento
6. Banco de dados local com SQLite

## Próximos passos
1. Adicionar autenticação por usuário
2. Criar perfis diferentes (admin, fisioterapeuta, responsável)
3. Permitir que o responsável veja apenas os dados do filho
4. Adicionar histórico completo do paciente
5. Melhorar a interface e validar regras de negócio

## Estrutura sugerida
- app.py: aplicação principal
- models/: regras de negócio
- services/: operações com banco
- templates/ ou páginas: interface
- data/: banco e arquivos locais

## Como usar este plano
Use este projeto como treinamento incremental:
- primeiro faça o cadastro
- depois a agenda
- depois o histórico
- depois a parte de permissões
