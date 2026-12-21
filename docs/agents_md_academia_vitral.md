# AGENTS.md — Contrato de Operação para Agentes

## 1. Guardrails Gerais
- Responda e explique sempre em **pt-BR**; mantenha termos técnicos e identificadores de código no padrão da stack.
- Trabalhe **apenas dentro da pasta raiz deste projeto**; nunca leia, edite ou execute comandos fora dela sem autorização explícita.
- Não exponha segredos, tokens ou credenciais reais em código, logs ou arquivos versionados.
- Proponha estrutura mínima antes de criar vários arquivos e peça confirmação antes de instalar dependências ou rodar comandos destrutivos.
- Após alterações relevantes, rode as verificações disponíveis (lint, tipos, testes ou build) e reporte o resultado real.

## 2. Ordem Obrigatória de Leitura (SSOT)
Antes de planejar ou escrever qualquer código, leia os documentos ativos nesta ordem:
1. **`GLOSSARY.md`** — vocabulário oficial, nomenclatura dupla das 5 estações e restrições de linguagem (NVT).
2. **`CONTEXT.md`** — propósito, público-alvo e fronteiras do produto (sem login, sem controle de membros).
3. **`DESIGN.md`** — fonte única de tokens visuais (**Tema Café na Mesa / `@vitral_luz_suave`**), tipografia, acessibilidade e UX.
4. **`PROJECT_GUIDELINES.md`** — engenharia, Git/commits, DoD e estrutura obrigatória de HTML/navegação (4 itens: `Início`, `Estações`, `Recursos`, `Sobre`).
5. **`PRODUCT.md`** e filhos (`PRODUCT-estacao-1.md` .. `PRODUCT-estacao-5.md`, `PRODUCT-recursos.md`) — rotas, seções, downloads e critérios de aceite.

## 3. Regras Anti-Duplicação e Resolução de Conflitos
- Não redefina tokens de cor, tipografia ou espaçamento fora de `DESIGN.md` (use variáveis CSS).
- Não duplique definições de domínio fora de `GLOSSARY.md`.
- Em caso de divergência, prevalece: **`GLOSSARY.md`** (termos) > **`DESIGN.md`** (visual) > **`PRODUCT*.md`** (escopo de rota) > **`PROJECT_GUIDELINES.md`** (execução).
- Ignore arquivos obsoletos (`DIRETRIZES DE DESIGN VITRAL.md`, pastas `old` ou rascunhos fora da v3.4).
- Respeite a **Regra de Ouro** (*"trilha, não meta"*, pausa e retorno sem culpa) e **não invente** rotas, PDFs, logins, gamificação ou conteúdo de apostila. Se algum arquivo em `/downloads/` ainda não existir no repositório, crie apenas a estrutura de referência/placeholder sinalizada.

## 4. Execução em Fatias & Verificação
Execute tarefas grandes em fatias verificáveis (1: base + `css/tokens.css` + layout; 2: `/` e `/recursos`; 3: Estações 1 a 5; 4: auditoria final).

Antes de concluir qualquer entrega relevante:
- Valide os critérios de aceite binários (`SIM / NÃO`) do `PRODUCT*.md` correspondente.
- Reporte de forma objetiva: **(a)** arquivos criados/alterados, **(b)** premissas assumidas e **(c)** pendências reais de conteúdo/PDFs do Google Drive.