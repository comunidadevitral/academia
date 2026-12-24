# Plano — Academia com estrutura de pastas e URLs limpas

Objetivo: sair do arquivo único com hash (#/) para estrutura igual à do site comunidadevitral.com.br: cada opção de menu e página com pasta própria e index.html, URL limpa sem hash, downloads por estação.

## Estrutura proposta no repositório comunidadevitral/academia, branch main

- index.html — home
- estacoes/index.html — mapa das 5 estações
- estacoes/1-trilha-de-novos/index.html
- estacoes/1-trilha-de-novos/passo-1/index.html até passo-9/index.html
- estacoes/2-praticando-o-caminho/index.html e passos quando houver conteúdo
- estacoes/3-fundamentos-da-fe/index.html
- estacoes/4-servico-e-gestao/index.html
- estacoes/5-multiplicacao-e-envio/index.html
- recursos/index.html
- recursos/cafe/index.html
- recursos/gapis/index.html
- recursos/rci/index.html
- recursos/panorama-biblico/index.html ou link externo canônico
- recursos/para-quem-acompanha/index.html
- recursos/para-quem-acompanha/mapa-trilha-de-novos/index.html
- sobre/index.html
- downloads/estacao-1/*.pdf (9 apostilas)
- downloads/estacao-2/ ... estacao-5/ quando houver
- downloads/recursos/ para guias PDF futuros
- assets/css/tokens.css, assets/css/academia.css, assets/css/print.css
- assets/js/academia.js apenas para menu, copiar e melhorias; navegação por links reais
- assets/img/ símbolo e imagens
- docs/ plano, molde do passo, operação e publicação
- README.md atualizado
- robots.txt com noindex enquanto site indicado, sitemap só se decidir indexar
- _redirects apenas para legado, nunca rewrite de página para home
- Legado com hash (#/...): o fragmento não chega ao servidor, então _redirects não o enxerga. A home nova leva um trecho curto de JS que lê o hash antigo e redireciona para a URL limpa equivalente (mapa rota antiga → pasta nova), para link já compartilhado não cair na home.

## Regras

- Nenhum href com #/; links internos limpos e relativos/absolutos consistentes.
- Cada página arquivo próprio, título e descrição próprios, voltar nomeado.
- Conteúdo Estação 1 copiado 100% preservado; só muda endereço e botões PDF.
- Recursos estante única; Mapa do facilitador em Recursos.
- PDF: abrir em nova aba e baixar, caminho /downloads/estacao-1/arquivo.pdf.
- Tema café à mesa e tokens únicos; testar antes de publicar para não quebrar como antes.
- Sem login e sem promessa de progresso.

## Migração

1. Criar estrutura local completa a partir do modelo aprovado.
2. Separar CSS/JS/imagens e conferir visual página por página.
3. Arquivar PDFs em downloads/estacao-1 e testar abrir/baixar.
4. Conferir links internos, externos, celular, impressão e acessibilidade.
5. Push na main com aprovação, por lotes verificáveis.
6. Configurar Cloudflare Pages na main, testar URLs limpas e legado com hash.
7. Atualizar README e docs de operação.
8. Replicar molde nas Estações 2 a 5 conforme conteúdo chegar.

## Riscos e cuidados

- PDF binário pela conexão GitHub falhou e ela só aceita arquivos de texto (UTF-8); os 9 PDFs já estão baixados e conferidos localmente (3,5 MB no total). Rota de envio a fechar antes do push final: upload dos 9 arquivos pela interface web do GitHub, na pasta downloads/estacao-1 da branch main — feito pelo navegador com o login do Isma ou por ele arrastando os arquivos. Sem isso, os botões apontam para arquivos que ainda não existem no repositório.
- Não apagar master antiga sem decisão; main vira oficial após validação.
- Evitar cópias divergentes: fonte única de componentes e dados por estação.

## Ajustes fechados

- Legado com hash: servidor não recebe trecho após #, então home nova lê hash antigo e redireciona no navegador para URL limpa equivalente.
- PDFs: conexão GitHub só aceita texto; 9 PDFs baixados e conferidos, envio para downloads/estacao-1 na main pela interface web do GitHub.
