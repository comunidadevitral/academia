# PRODUCT.md — Recursos: Estante de Apoio (`/recursos`)

> **Documento Filho de:** `PRODUCT.md` (Academia Vitral)  
> **Comunidade Vitral — IPIB São José do Rio Preto**  
> **Rota:** `/recursos`  
> **Arquitetura-base:** Trilha Vitral v3.4  
> **Acesso:** 100% aberto e público (sem login, sem controle de membros, sem banco de dados)

---

## 1. Propósito da Página

A página **`/recursos`** funciona como a **estante de apoio aberta** da Academia Vitral. Enquanto as rotas `/estacoes/1-acolhida` até `/estacoes/5-cuidado` conduzem a jornada passo a passo, `/recursos` reúne em um só lugar **ferramentas práticas do cotidiano, documentos-mãe, guias de transição, apostilas do facilitador e links úteis** — mantendo as páginas das estações leves e sem poluição visual.

### Herança Inegociável do Produto Principal
* **Tema Café na Mesa:** Sensação de consultar um caderno de apoio organizado ao lado da xícara de café, sem frieza de portal corporativo.
* **Identidade `@vitral_luz_suave`:**
  * Fundo papel creme (`#F6F2E9`), texto marrom café (`#3D3228`), superfícies `#FCFBF7` com borda `#E6DDD0`.
  * **Cor de Destaque:** **Dourado Luz Solar (`#E8C37D`)** para realces sutis, combinando com as cores dos 3 Eixos quando referenciar estações.
  * Tipografia: `Montserrat` (títulos) e `Inter` (corpo e UI).
* **Regra de Ouro:** *"Trilha, não meta / fila indiana"*. Sem barra de progresso obrigatória, sem gamificação e com permissão explícita para **pausa e retorno sem culpa**.

---

## 2. Arquitetura Visual da Página (`/recursos`)

1. **Breadcrumb & Voltar:** `← Voltar para a Mesa Posta (/)`.
2. **Hero da Página:**
   * Rótulo em destaque: **`Recursos & Apoios`**
   * Subtítulo acolhedor: *"Ferramentas simples, guias de transição e documentos de apoio para o seu dia a dia, para o PG e para quem facilita a mesa."*
3. **Seção 1 — Ferramentas Práticas do Dia a Dia:** Grid de cartões clicáveis / expansíveis ou links diretos para leitura rápida:
   * **C.A.F.É.** (*Coração, Alma, Força, Entendimento*) — check-in pessoal e equilíbrio na Regra de Vida.
   * **G.A.P.I.S.** — roteiro leve de oração no trânsito e na rotina.
   * **Termômetro do Ritmo (Sinal Verde / Amarelo / Vermelho)** — autoavaliação para prevenir exaustão em quem serve e facilita.
   * **`/rci`** *(atalho opcional para página dedicada de consulta rápida)* — reunindo C.A.F.É., G.A.P.I.S. e check-in de ritmo.
4. **Seção 2 — Documentos-Mestre da Trilha Vitral:**
   * **Mapa da Jornada do Discípulo** (`mapa-da-jornada.pdf`) — porta de entrada de 2 minutos para visitantes e novos participantes.
   * **A Trilha Vitral (v3.4) — Arquitetura Curricular** (`trilha-vitral-v3.4.pdf`) — visão completa das 5 estações, eixos, frutos e governança para liderança e facilitadores.
5. **Seção 3 — Guias de Transição Reunidos (`1 → 2` a `4 → 5`):** Cards compactos em linha ou grade 2x2 para download direto de `/downloads/transicoes/`:
   * `guia-transicao-1-para-2.pdf` — *Estação 1 (`1 · Acolhida`) → Estação 2 (`2 · Caminhada`)*
   * `guia-transicao-2-para-3.pdf` — *Estação 2 (`2 · Caminhada`) → Estação 3 (`3 · Raízes`)*
   * `guia-transicao-3-para-4.pdf` — *Estação 3 (`3 · Raízes`) → Estação 4 (`4 · Serviço`)*
   * `guia-transicao-4-para-5.pdf` — *Estação 4 (`4 · Serviço`) → Estação 5 (`5 · Cuidado`)*
   * *(Bônus interno da Estação 2)* `guia-transicao-etapa-1-para-2.pdf` — *Etapa 1 → Etapa 2*
6. **Seção 4 — Apostilas do Facilitador:** Download consolidado das apostilas de apoio (Estações 1, 2 e 4), facilitando a preparação de encontros.
7. **Seção 5 — Links Úteis & Vida da Casa:**
   * Atalho para leitura bíblica na **NVT** (tradução padrão da Trilha Vitral).
   * Informações práticas da Comunidade Vitral (IPIB São José do Rio Preto): encontros aos domingos (café 30 min antes) e site principal `comunidadevitral.com.br`.
8. **Navegação Rápida para as 5 Estações:** Faixa discreta no rodapé com pílulas/links para `1 · Acolhida`, `2 · Caminhada`, `3 · Raízes`, `4 · Serviço` e `5 · Cuidado`.
9. **Rodapé Institucional:** Assinatura *"ver `docs/project_guidelines_md_academia_vitral.md` (fonte única da frase)"* + `comunidadevitral.com.br`.

---

## 3. Mapeamento de Downloads (`/downloads/`)

| Categoria | Arquivo / Recurso | Caminho Sugerido |
| :--- | :--- | :--- |
| **Mestre** | Mapa da Jornada do Discípulo | `/downloads/mapa-da-jornada.pdf` |
| **Mestre** | Trilha Vitral (v3.4) — Arquitetura Curricular | `/downloads/trilha-vitral-v3.4.pdf` |
| **Transição** | Guia de Transição `1 → 2` | `/downloads/transicoes/guia-transicao-1-para-2.pdf` |
| **Transição** | Guia de Transição `2 → 3` | `/downloads/transicoes/guia-transicao-2-para-3.pdf` |
| **Transição** | Guia de Transição `3 → 4` | `/downloads/transicoes/guia-transicao-3-para-4.pdf` |
| **Transição** | Guia de Transição `4 → 5` | `/downloads/transicoes/guia-transicao-4-para-5.pdf` |
| **Transição** | Guia de Transição Estação 2 (Etapa 1 → 2) | `/downloads/estacao-2/guia-transicao-etapa-1-para-2.pdf` |
| **Facilitador** | Apostila do Facilitador — Estação 1 | `/downloads/estacao-1/estacao-1-apostila-facilitador.pdf` |
| **Facilitador** | Apostila do Facilitador — Estação 2 | `/downloads/estacao-2/estacao-2-apostila-facilitador.pdf` |
| **Facilitador** | Apostila do Facilitador — Estação 4 | `/downloads/estacao-4/estacao-4-apostila-facilitador.pdf` |

> **Regra de Higiene:** Ignorar completamente quaisquer arquivos ou subpastas contendo `old`.

---

## 4. Critérios de Aceite Binários (Validação do Agente)

Antes de considerar `/recursos` concluída, o agente deve responder **SIM** para todos os itens abaixo:

1. **Rota correta:** A página responde em `/recursos`? `[SIM / NÃO]`
2. **Acesso aberto:** A página funciona 100% sem login, senha, cadastro ou controle de membros? `[SIM / NÃO]`
3. **Tema e Paleta:** O fundo creme papel (`#F6F2E9`), texto marrom café (`#3D3228`) e detalhes em Dourado Luz Solar (`#E8C37D`) estão aplicados? `[SIM / NÃO]`
4. **Regra de Ouro:** Não há barra de progresso obrigatória, gamificação ou pressão por desempenho? `[SIM / NÃO]`
5. **Ferramentas práticas:** Os blocos de **C.A.F.É.**, **G.A.P.I.S.** e **Termômetro do Ritmo (Sinal Verde)** estão claros e acessíveis? `[SIM / NÃO]`
6. **Documentos-mestre:** Existem links de download para o *Mapa da Jornada do Discípulo* e a *Trilha Vitral (v3.4)*? `[SIM / NÃO]`
7. **Guias de Transição:** Todos os 4 guias (`1→2`, `2→3`, `3→4`, `4→5`) estão agrupados com links de download diretos? `[SIM / NÃO]`
8. **Apostilas do Facilitador:** As apostilas das Estações 1, 2 e 4 possuem links dedicados? `[SIM / NÃO]`
9. **Higiene de arquivos:** Nenhum arquivo ou pasta `old` foi referenciado ou exposto na interface? `[SIM / NÃO]`
10. **Navegação para as Estações:** Existem links claros para voltar à Home (`/`) e acessar qualquer uma das 5 estações? `[SIM / NÃO]`
11. **Responsividade mobile-first:** Todos os cards, botões de download e textos têm boa leitura e espaçamento no celular? `[SIM / NÃO]`