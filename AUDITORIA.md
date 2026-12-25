# AKEMI — auditoria revisada

## Identidade
O `CORE/app.py` recebido nesta conversa usa `PERSONA = obter_personalidade()` e o `CORE/personalidade.py` define AKEMI como identidade oficial, inclusive dizendo para não usar MARKez/Meilin como identidade. Não encontrei instrução positiva para se apresentar como MARKez no arquivo recebido. Ajustei o caminho configurável do banco para priorizar `AKEMI_DB_PATH`, preservando `MEILIN_DB_PATH` como compatibilidade antiga.

## Agente principal escolhido
A única versão Desktop incluída é `DESKTOP/akemi_desktop_assistida.py`: Gemini + captura/cliques/teclado + arquivos restritos + pesquisa web + voz do navegador + validação para IP Tailscale privado. Não misturei os outros módulos Desktop enviados.

## O que está ligado e o que não está
- O agente Desktop usa Gemini e pesquisa pública via DDGS; depende de chave Gemini e internet.
- A interface Desktop não está conectada ao `CORE/app.py` nem ao chat Zapia. São dois programas separados.
- `politica_autonomia.py` está chamado pelo agente como verificação por categoria da ferramenta, mas isso não é uma sandbox do Windows nem uma proteção semântica capaz de identificar com certeza o efeito de cada clique. A automação visual ainda pode acionar qualquer app visível. Supervisione as tarefas.
- Voz e ditado usam APIs do navegador; disponibilidade, idioma e voz dependem do navegador/Windows. Microfone remoto pode exigir HTTPS e permissão do navegador.
- `CORE/app.py` mantém SQLite local; não há Supabase configurado. Há código opcional do Home Assistant para luzes/interruptores; não validado contra um servidor real. Codex não está conectado.
- O Desktop não tem shell/terminal, não executa conteúdo baixado da web e só pode listar/ler/criar arquivos permitidos dentro da pasta autorizada. Não use telas bancárias, pagamentos, compras, mensagens ou conteúdo sensível.

## Acesso remoto
Por padrão, só localhost. Para acesso remoto, ambos aparelhos precisam estar no mesmo Tailscale; configurar `AKEMI_HOST` como o IP Tailscale IPv4 privado (100.64.0.0/10) do PC e usar senha >=20 caracteres e segredo de sessão >=32. O agente recusa `0.0.0.0` e IPs fora da faixa. Não encaminhe a porta no roteador nem exponha à internet pública. Isso ainda precisa ser testado no Windows do usuário.

## Banco e dados
O chat cria/usa um SQLite local ao lado do app (ou o caminho configurado em `AKEMI_DB_PATH`). Não incluí o banco antigo citado porque ele não veio como anexo nesta conversa. Não sobrescreva a cópia original; faça backup antes de migração.
