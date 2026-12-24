# AKEMI — pacote organizado

## Conteúdo
- `CORE/app.py`: aplicativo principal Streamlit/Gemini, com a identidade antiga substituída pela personalidade oficial da AKEMI.
- `CORE/personalidade.py`: personalidade oficial em módulo independente.
- `DESKTOP/akemi_desktop_assistida.py`: agente desktop separado; não é controle irrestrito do computador.
- `DATABASE/akemi.sqlite3`: cópia do banco antigo, preservada como base de dados.
- `requirements.txt`: dependências Python.
- `CONFIGURACAO/.env.example`: modelo sem nenhuma chave secreta.
- `INICIAR_AKEMI_WEB.bat`: cria ambiente virtual, instala dependências e inicia o app.

## Primeiro uso no Windows
1. Extraia a pasta ZIP.
2. Abra `CONFIGURACAO` e faça uma cópia de `.env.example`, renomeando a cópia para `.env`.
3. Coloque sua chave NOVA do Gemini em `GEMINI_API_KEY=` dentro de `CONFIGURACAO/.env`.
4. Execute `INICIAR_AKEMI_WEB.bat`.

## Segurança importante
- Não compartilhe o arquivo `.env`.
- Uma chave de API que já tenha sido exposta deve ser revogada no painel do provedor e substituída por uma nova.
- O ZIP não contém chaves de API reais.
- O banco SQLite incluído é uma cópia do arquivo antigo; mantenha um backup antes de qualquer migração ou limpeza.
- O agente desktop permanece separado do app web. Revise permissões e confirme ações sensíveis antes de habilitar operações.

## Observações técnicas
- A voz atualmente disponível no aplicativo depende do navegador/Windows (Web Speech API); não é uma voz proprietária da AKEMI.
- A integração com ferramentas de desenvolvimento/Codex não está configurada neste pacote.
- Os arquivos originais enviados foram copiados para esta estrutura; os originais não foram sobrescritos.
