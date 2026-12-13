# Instalação

1. Extraia o ZIP e copie o conteúdo da pasta JohnMcArt para a raiz do repositório público JohnMcArt/JohnMcArt (incluindo a pasta oculta .github).
2. Faça commit e push na branch padrão.
3. Na aba Actions, habilite os workflows se necessário. Selecione “Atualizar mapa espectral” e clique em Run workflow.
4. O workflow atualiza assets/contributions.svg diariamente, usando o token automático do GitHub. O repositório precisa permitir escrita pelo GitHub Actions; regras de proteção de branch podem impedir o commit.

O mapa inicial é um aviso de configuração, sem dados inventados. A API e a execução remota ainda não foram testadas. A reprodução da animação SVG depende do suporte do visualizador. Os cartões externos também dependem de disponibilidade dos serviços.
