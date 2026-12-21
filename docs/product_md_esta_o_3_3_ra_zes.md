# PRODUCT.md — Estação 3: 3 · Raízes (Fundamentos da Fé)

> **Documento Filho de:** `PRODUCT.md` (Academia Vitral)  
> **Comunidade Vitral — IPIB São José do Rio Preto**  
> **Rota:** `/estacoes/3-raizes`  
> **Arquitetura-base:** Trilha Vitral v3.4 (Eixo 2: Formar & Enraizar)  
> **Fruto / Dimensão:** Mordomo (Saber) — administra com fidelidade a verdade e os mistérios de Deus  
> **Pergunta-Chave:** *O que creio?*  
> **Acesso:** 100% aberto e público (sem login, sem controle de membros, sem banco de dados)

---

## 1. Propósito da Página

A página **`/estacoes/3-raizes`** apresenta a base bíblica e confessional da fé cristã reformada na Academia Vitral, com linguagem acessível, mansa e conectada ao cotidiano de São José do Rio Preto. Ela organiza os **8 passos oficiais validados na v3.4** — estruturados em torno dos **4 Atos da Cosmovisão Bíblica** (*Criação, Queda, Redenção e Consumação*) e citações na **NVT** — além do **Guia de Transição `3 → 4`**.

### Herança Inegociável do Produto Principal
* **Tema Café na Mesa:** Doutrina saudável é conversa à mesa com café quente, não sala de aula fria nem debate defensivo ("fé de vidro").
* **Identidade `@vitral_luz_suave`:**
  * Fundo papel creme (`#F6F2E9`), texto marrom café (`#3D3228`), superfícies `#FCFBF7` com borda `#E6DDD0`.
  * **Cor de Destaque da Estação 3 (Eixo 2 — Formar & Enraizar):** **Azul Calmo (`#7E9EB2`)** com detalhes suaves em **Âmbar/Dourado (`#E8C37D`)**, e ícone linear de árvore frutífera.
  * Tipografia: `Montserrat` (títulos) e `Inter` (corpo e UI).
* **Regra de Ouro:** *"Trilha, não meta / fila indiana"*. Sem barra de progresso obrigatória, sem provas ou avaliações, com espaço seguro para o *"não sei"* e permissão explícita para **pausa e retorno sem culpa**.

---

## 2. Formato de Consumo

Padrão híbrido leve (**Leitura de Resumo na Web + Download Direto em `/downloads/estacao-3/`**):
* **Na tela (Web):** Cards limpos por passo exibindo número, título oficial, foco/ato da cosmovisão em 1–2 linhas e botão de download direto (`PDF`).
* **Nos arquivos locais (Cloudflare Pages):** Servidos diretamente de `/downloads/estacao-3/` com atributo `download` e nomenclatura previsível (ignorando quaisquer versões antigas como `A Aliança` ou pastas `old`).

---

## 3. Arquitetura Visual da Página (`/estacoes/3-raizes`)

1. **Breadcrumb & Voltar:** `← Voltar para a Mesa Posta (/)` e atalho para `Estação 2 (2 · Caminhada)`.
2. **Hero da Estação (Destaque Azul Calmo `#7E9EB2`):**
   * Ícone linear de árvore frutífera.
   * Rótulo público em destaque: **`3 · Raízes`**
   * Rótulo técnico discreto: `Estação 3 — Fundamentos da Fé · 8 passos`
   * Pergunta-chave: *"O que creio?"*
   * Subtítulo acolhedor: *"Enraizados na graça de Deus. Um espaço seguro para perguntas sinceras, sem pressa e sem debate frio."*
   * Faixa visual leve com os **4 Atos da Cosmovisão:** `Criação → Queda → Redenção → Consumação`.
3. **Grid / Lista dos 8 Passos Oficiais:** Cartões minimalistas em ordem de 1 a 8 (mobile: 1 coluna; desktop: 2 ou 4 colunas).
4. **Bloco de Dinâmica à Mesa (O Tripé):** Card discreto explicando como cada encontro acontece na prática:
   * `1) Pergunta Real (15 min)` → `2) Raiz na Escritura NVT & Confissão (30 min)` → `3) Mesa de Diálogo aberta ao "não sei" (30 min)`.
5. **Bloco de Apoio & Transição:** Download do **Guia de Transição — Estação 3 → Estação 4** (`guia-transicao-3-para-4.pdf`).
6. **Conexão com `/recursos`:** Atalhos diretos para **C.A.F.É.**, **G.A.P.I.S.** e **Mapa da Jornada do Discípulo**.
7. **Navegação entre Estações (Saída Natural):**
   * *Anterior:* `← 2 · Caminhada` (`/estacoes/2-caminhada`)
   * *Próxima:* `4 · Serviço →` (`/estacoes/4-servico`)
8. **Rodapé Institucional:** Assinatura *"ver `docs/project_guidelines_md_academia_vitral.md` (fonte única da frase)"* + `comunidadevitral.com.br`.

---

## 4. Mapeamento Oficial de Conteúdo e Downloads

| Nº | Título Oficial do Passo | Foco / Resumo na Tela | Arquivo Sugerido (`/downloads/estacao-3/`) |
| :--- | :--- | :--- | :--- |
| **1** | A Revelação de Deus | Revelação geral e especial, inspiração das Escrituras (NVT) e ambiente seguro para dúvidas. | `estacao-3-passo-01.pdf` |
| **2** | A Trindade e a Soberania de Deus | Trindade, soberania e atributos de Deus com aplicação prática para a vida real. | `estacao-3-passo-02.pdf` |
| **3** | Criação, Queda e Pecado | Introduz os atos **Criação** e **Queda** — como tudo começou e por que a vida é quebrada. | `estacao-3-passo-03.pdf` |
| **4** | A Pessoa e Obra de Cristo | Inaugura o ato **Redenção** e explica termos teológicos na mesma frase (*Solus Christus*). | `estacao-3-passo-04.pdf` |
| **5** | A Obra do Espírito Santo | Pessoa, obra e fruto do Espírito Santo sustentando a caminhada cristã. | `estacao-3-passo-05.pdf` |
| **6** | Salvação e Vida Cristã | Graça antes de esforço (*Sola Gratia / Sola Fide*); justificação e santificação em linguagem clara. | `estacao-3-passo-06.pdf` |
| **7** | A Igreja e os Sacramentos | Ofícios presbiterianos (IPIB), Batismo e Ceia como sinais visíveis da graça. | `estacao-3-passo-07.pdf` |
| **8** | Esperança e Consumação | Conclui o ato **Consumação** (novos céus e nova terra) e faz ponte natural para a Estação 4 (*Serviço & Gestão*). | `estacao-3-passo-08.pdf` |

### Materiais Complementares (Fora da contagem dos 8 passos)
* **Guia de Transição (`3 → 4`):** `guia-transicao-3-para-4.pdf` — ponte suave de *Fundamentos da Fé* para *Serviço & Gestão*.

> **Regra de Higiene:** Ignorar completamente quaisquer arquivos legados fora da pasta ativa (como versões antigas de *`ESTAÇÃO 3: A ALIANÇA`*) ou pastas `old`.

---

## 5. Critérios de Aceite Binários (Validação do Agente)

Antes de considerar `/estacoes/3-raizes` concluída, o agente deve responder **SIM** para todos os itens abaixo:

1. **Rota correta:** A página responde em `/estacoes/3-raizes`? `[SIM / NÃO]`
2. **Acesso aberto:** A página funciona 100% sem login, senha, cadastro ou controle de membros? `[SIM / NÃO]`
3. **Tema e Paleta:** O fundo creme papel (`#F6F2E9`), texto marrom café (`#3D3228`) e destaque em Azul Calmo (`#7E9EB2`) estão aplicados? `[SIM / NÃO]`
4. **Regra de Ouro:** Não há barra de progresso obrigatória, provas, notas ou trava sequencial entre os passos? `[SIM / NÃO]`
5. **Nomenclatura dupla:** O rótulo público (`3 · Raízes`) e o técnico (`Estação 3 — Fundamentos da Fé`) estão ambos visíveis e claros? `[SIM / NÃO]`
6. **Integridade dos 8 passos:** Todos os 8 passos oficiais validados na v3.4 estão listados na ordem correta com links para `/downloads/estacao-3/`? `[SIM / NÃO]`
7. **4 Atos da Cosmovisão:** Os atos *Criação, Queda, Redenção e Consumação* estão claramente visíveis na experiência da estação? `[SIM / NÃO]`
8. **Guia de Transição `3 → 4`:** O card e o link de download do Guia de Transição `3 → 4` estão presentes? `[SIM / NÃO]`
9. **Higiene de arquivos:** Nenhum arquivo legado (`A Aliança` ou `old`) foi referenciado ou exposto na interface? `[SIM / NÃO]`
10. **Navegação entre estações:** Existem links claros para voltar à **Estação 2** (`/estacoes/2-caminhada`) e avançar para a **Estação 4** (`/estacoes/4-servico`)? `[SIM / NÃO]`
11. **Responsividade mobile-first:** Todos os cards, botões de download e textos têm boa leitura e espaçamento no celular? `[SIM / NÃO]`