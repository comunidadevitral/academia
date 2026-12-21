# PROJECT_GUIDELINES.md — Diretrizes de Desenvolvimento

> **Escopo:** Como engenheiros e agentes constroem, versionam e validam o repositório da **Academia Vitral** (site estático no Cloudflare Pages).  
> Regras visuais e tokens vivem em **`DESIGN.md`**. Termos de domínio vivem em **`GLOSSARY.md`**. Escopo funcional vive em **`PRODUCT*.md`**.

---

## 1. Idioma & Vocabulário
* Comunicação e textos de interface **sempre em português brasileiro**.
* Use os termos oficiais de `GLOSSARY.md` (incluindo nomenclatura dupla das 5 estações).
* Citações bíblicas exclusivamente na **NVT** (Nova Versão Transformadora), no formato `(Livro Cap.Ver, NVT)`.

---

## 2. Stack & Estrutura de Código
* Site **100% estático** (HTML5 + CSS/Tailwind + JS leve), pronto para deploy direto no **Cloudflare Pages**.
* **Zero Backend:** não adicionar autenticação, cookies de rastreamento ou banco de dados.
* **Tokens e Design:** nunca usar cores ou sombras hard-coded fora de `DESIGN.md`. Usar variáveis CSS (`--fw-regular`, `--fw-medium`, `--fw-semibold`, `--fw-bold`, `--shadow-md`, `--shadow-lg`, etc.).
* **Layout & Navegação:**
  * `scroll-margin-top: 80px` em seções alvo de âncora.
  * `overflow-x: hidden` no `body`.
  * CTAs desabilitados devem usar `<button type="button" disabled>` (nunca `<a aria-disabled="true">`).

---

## 3. Estrutura Obrigatória de Páginas HTML
Todo arquivo `.html` deve ser uma página completa (`<!DOCTYPE html>`, `<html lang="pt-BR">`, `<head>`, `<body>`), sem âncoras quebradas:

* **Cabeçalho (`<header>`):**
  * Logo apontando sempre para `/` (`index.html`), nunca para âncora `#inicio`.
  * `<nav class="nav-desktop">` com **4 itens**: `Início` (`/`), `Estações` (`/#jornada`), `Recursos` (`/recursos`), `Sobre` (`/sobre`).
  * `<button class="nav-toggle">` para menu mobile.
  * Item ativo com `aria-current="page"` e `class="active"`.
* **Navegação Mobile (`<nav class="bottom-nav">`):**
  * Os mesmos **4 itens** do header, com área de toque mínima de `48×48dp` e `aria-current="page"` no ativo.
* **Rodapé (`<footer>`):**
  * Assinatura acolhedora (*"A mesa está posta. O café está fresco. Tem lugar para mais um."*) — **fonte única desta frase** (os demais documentos apenas referenciam) + `Academia Vitral · IPIB São José do Rio Preto · comunidadevitral.com.br`.

---

## 4. Práticas de Git, Qualidade & Definição de Pronto (DoD)
* **Branching:** Use `feature/nome` ou `fix/nome`; nunca faça commits diretos na `main`.
* **Commits:** Padrão *Conventional Commits* (`feat:`, `fix:`, `chore:`, `docs:`).
* **Definição de Pronto (DoD):**
  1. Critérios de aceite binários do `PRODUCT*.md` correspondente marcados como `SIM`.
  2. Conformidade visual e de contraste (WCAG 2.1 AA) conferida com `DESIGN.md`.
  3. Nenhum arquivo ou pasta `old` referenciado em links de `/downloads/`.
  4. Revisão manual/automatizada concluída sem links quebrados ou `AI slop`.
