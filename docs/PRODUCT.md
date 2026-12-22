# PRODUCT.md — Estação 1: 1 · Acolhida (Trilha de Novos)

> **Documento Filho de:** `PRODUCT.md` (Academia Vitral)
> **Comunidade Vitral — IPIB São José do Rio Preto**
> **Rota:** `/estacoes/1-acolhida`
> **Arquitetura-base:** Trilha Vitral v3.4 (Eixo 1: Acolher & Pertencer)
> **Fruto / Dimensão:** Filho (Ser)
> **Pergunta-Chave:** *Quem sou eu?*
> **Acesso:** 100% aberto e público (sem login, sem controle de membros, sem banco de dados)

---

## 1. Propósito da Página

A página **`/estacoes/1-acolhida`** é a porta de entrada prática da jornada de discipulado na Academia Vitral. Ela acolhe quem acabou de chegar à mesa, apresenta os **9 passos oficiais da Trilha de Novos** sem jargão religioso pesado e oferece acesso direto aos materiais de estudo, à **Apostila do Facilitador** e ao **Guia de Transição `1 → 2`**.

### Herança Inegociável do Produto Principal
* **Tema Café na Mesa:** Sensação de hospitalidade, conversa sem pressa e ausência de máscaras.
* **Identidade `@vitral_luz_suave`:**
  * Fundo papel creme (`#F6F2E9`), texto marrom café (`#3D3228`), superfícies `#FCFBF7` com borda `#E6DDD0`.
  * **Cor de Destaque da Estação 1:** **Verde Sálvia (`#8FA876`)** para badges, ícones (broto/muda) e detalhes sutis do cabeçalho.
  * Tipografia: `Montserrat` (títulos) e `Inter` (corpo e UI).
* **Regra de Ouro:** *"Trilha, não meta / fila indiana"*. Sem barra de progresso obrigatória, sem gamificação, sem bloqueio sequencial entre os passos e com permissão explícita para **pausa e retorno sem culpa**.

---

## 2. Formato de Consumo (Padrão Híbrido Leve)

Como o campo de formato foi mantido aberto no pedido, a especificação padrão recomendada é **Leitura de Resumo na Web + Download Direto em `/downloads/estacao-1/`** *(o agente pode desativar o bloco de resumo longo caso prefira operar apenas como catálogo de download)*:

* **Na tela (Web):** Card limpo por passo exibindo número, título oficial, foco em 1–2 linhas e botão de download direto (`PDF` / `MD`).
* **Nos arquivos locais (Cloudflare Pages):** Servidos diretamente de `/downloads/estacao-1/` com atributo `download` e nomenclatura previsível (ignorando qualquer arquivo ou subpasta `old`).

---

## 3. Arquitetura Visual da Página (`/estacoes/1-acolhida`)

1. **Breadcrumb & Voltar:** Link discreto `← Voltar para a Mesa Posta (/)`.
2. **Hero da Estação (Destaque Verde Sálvia `#8FA876`):**
   * Ícone linear de broto/muda.
   * Rótulo público em destaque: **`1 · Acolhida`**
   * Rótulo técnico discreto: `Estação 1 — Trilha de Novos · 9 passos`
   * Pergunta-chave: *"Quem sou eu?"*
   * Subtítulo acolhedor: *"Venha como você está. Há lugar para você à mesa — sem pressa, sem culpa e no seu ritmo."*
   * Nota de pausa: *"Você pode ler, pausar quando a vida apertar e voltar depois sem culpa."*
3. **Grid / Lista dos 9 Passos Oficiais:** Cartões minimalistas em ordem de 1 a 9 (mobile: 1 coluna; desktop: 2 ou 3 colunas).
4. **Bloco de Apoio para Facilitadores & Liderança:** Cartão em tom creme diferenciado com:
   * Download da **Apostila do Facilitador (Anexo — Base Bíblica e Teológica)**.
   * Download do **Guia de Transição — Estação 1 → Estação 2**.
5. **Conexão com `/recursos` (Ferramentas Vivas):** Faixa compacta com atalhos diretos para:
   * **C.A.F.É.** (Coração, Alma, Força, Entendimento — apresentado no Passo 4).
   * **G.A.P.I.S.** (oração no cotidiano/trânsito — apresentado no Passo 4).
   * **Mapa da Jornada do Discípulo** (visão geral de 2 minutos para visitantes).
6. **Fluxo de Saída Natural (Próxima Estação):**
   * Card de convite suave para **`2 · Caminhada` (Estação 2 — Praticando o Caminho)** em `/estacoes/2-caminhada`, reforçando que a transição acontece quando fizer sentido, sem pressão.
7. **Rodapé Institucional:** Assinatura *"ver `docs/project_guidelines_md_academia_vitral.md` (fonte única da frase)"* + `comunidadevitral.com.br`.

---

## 4. Materiais Complementares (Fora da contagem dos 9 passos)
* **Apostila do Facilitador (Anexo):** `estacao-1-apostila-facilitador.pdf` — base bíblica e teológica de cada passo, além do princípio de pausa e retorno sem culpa.
* **Guia de Transição (`1 → 2`):** `guia-transicao-1-para-2.pdf` — ponte suave da *Trilha de Novos* para *Praticando o Caminho*.

> **Regra de Higiene:** Ignorar completamente quaisquer subpastas ou arquivos contendo `old` ou `Não precisa`.

---

## 5. Critérios de Aceite Binários (Validação do Agente)

Antes de considerar `/estacoes/1-acolhida` concluída, o agente deve responder **SIM** para todos os itens abaixo:

1. **Rota correta:** A página responde em `/estacoes/1-acolhida`? `[SIM / NÃO]`
2. **Acesso aberto:** A página funciona 100% sem login, senha, cadastro ou controle de membros? `[SIM / NÃO]`
3. **Tema e Paleta:** O fundo creme papel (`#F6F2E9`), texto marrom café (`#3D3228`) e destaque em Verde Sálvia (`#8FA876`) estão aplicados? `[SIM / NÃO]`
4. **Regra de Ouro:** Não há barra de progresso obrigatória, gamificação, pontuação ou trava sequencial entre passos? `[SIM / NÃO]`
5. **Nomenclatura dupla:** O rótulo público (`1 · Acolhida`) e o técnico (`Estação 1 — Trilha de Novos`) estão ambos visíveis e claros? `[SIM / NÃO]`
6. **Integridade dos 9 passos:** Todos os 9 passos oficiais (do Passo 1 ao Passo 9) estão listados na ordem correta com links para `/downloads/estacao-1/`? `[SIM / NÃO]`
7. **Materiais de apoio:** A **Apostila do Facilitador** e o **Guia de Transição `1 → 2`** possuem cards e links de download dedicados? `[SIM / NÃO]`
8. **Higiene de arquivos:** Nenhum arquivo ou pasta `old` foi referenciado ou exposto na interface? `[SIM / NÃO]`
9. **Conexão com `/recursos`:** Existem links funcionais para **C.A.F.É.**, **G.A.P.I.S.** e **Mapa da Jornada do Discípulo** em `/recursos`? `[SIM / NÃO]`
10. **Saída para Estação 2:** Existe um CTA claro e acolhedor apontando para `/estacoes/2-caminhada` (`2 · Caminhada`)? `[SIM / NÃO]`
11. **Responsividade mobile-first:** Todos os cards, botões de download e textos têm boa leitura e espaçamento no celular? `[SIM / NÃO]`

---

## 6. Mapeamento Oficial de Conteúdo e Downloads

| Nº | Título Oficial do Passo | Foco / Resumo na Tela | Arquivo Sugerido (`/downloads/estacao-1/`) |
| :-: | :--- | :--- | :--- |
| **1** | Quem Somos e Como Caminhamos Juntos | Acolhimento em Rio Preto, valores (Simples, Missional, Acolhedor), Treliça e Videira e Cordão de 3 Dobras. | `estacao-1-passo-01.pdf` |
| **2** | Quem Somos Diante de Deus | Identidade à luz da graça, os 4 Atos da Grande História (Criação, Queda, Redenção e Restauração) e mesa para todos. | `estacao-1-passo-02.pdf` |
| **3** | A Segurança da Fé | Salvação como presente, não conquista (Ef 2.8–9); certeza firmada na promessa de Deus (Jo 5.24). | `estacao-1-passo-03.pdf` |
| **4** | O Ritmo da Vida com Deus | Ferramentas sustentáveis: **C.A.F.É.**, **G.A.P.I.S.** e os 3 lugares da fé. | `estacao-1-passo-04.pdf` |
| **5** | Seu Lugar no Vitral | Descoberta de dons (Rm 12, 1Co 12, Ef 4), limites sagrados (*"Ritmo, não corrida"*) e conexão com as 4 áreas. | `estacao-1-passo-05.pdf` |
| **6** | Os Sinais da Caminhada | Batismo (*"abraço antes do pedido"*) e Ceia (*"mesa que continua posta"*). | `estacao-1-passo-06.pdf` |
| **7** | Fazer Parte da Família | Participar vs. pertencer; direitos e deveres (Constituição IPIB, Arts. 18–19) e Aliança. | `estacao-1-passo-07.pdf` |
| **8** | Celebração e Envio | Retrospectiva, acolhimento das *"perguntas que ainda ficaram"*, envio para a cidade e integração em PG. | `estacao-1-passo-08.pdf` |
| **9** | Preparação para a Membresia | Ponte acolhedora para a membresia oficial: identidade IPIB (1903), governança presbiteriana, visão panorâmica dos Cinco Solas e Mordomia. | `estacao-1-passo-09.pdf` |

### Materiais Complementares (Fora da contagem dos 9 passos)
* **Apostila do Facilitador (Anexo):** `estacao-1-apostila-facilitador.pdf` — base bíblica e teológica de cada passo, além do princípio de pausa e retorno sem culpa.
* **Guia de Transição (`1 → 2`):** `guia-transicao-1-para-2.pdf` — ponte suave da *Trilha de Novos* para *Praticando o Caminho*.

> **Regra de Higiene:** Ignorar completamente quaisquer subpastas ou arquivos contendo `old` ou `Não precisa`.

---

## 7. Fluxo de Saída Natural (Próxima Estação)

- Card de convite suave para **`2 · Caminhada` (Estação 2 — Praticando o Caminho)** em `/estacoes/2-caminhada`, reforçando que a transição acontece quando fizer sentido, sem pressão.  
- **Link direto:** `/estacoes/2-caminhada` → card "2 · Caminhada".

---

## 8. Navegação Rápida para as 5 Estações

Faixa discreta no rodapé com pílulas/links para `1 · Acolhida`, `2 · Caminhada`, `3 · Raízes`, `4 · Serviço` e `5 · Cuidado`.

---

## 9. Rodapé Institucional

Assinatura *"ver `docs/project_guidelines_md_academia_vitral.md` (fonte única da frase)"* + `comunidadevitral.com.br`.

---

## 10. Design System Tokens (Referências)

- **Paleta:** `#F6F2E9` (neutral-bg), `#3D3228` (charcoal-dark), `#8FA876` (accent-estacao-1), `#E6DDD0` (border-warm), `#FCFBF7` (surface-card).
- **Tipografia:** Montserrat (display/h1/titulares), Inter (body/corpo e UI).
- **Espaçamentos:** section clamp(3.25rem, 8vw, 6.5rem), space clamp(1.25rem, 3.4vw, 2.5rem).
- **Raios:** md 10px, pill 999px.
- **Shadow:** SM `--shadow-sm`, MD `--shadow-md`, LG `--shadow-lg`.

---

## 11. Links Úteis & Vida da Casa

* Atalho para leitura bíblica na **NVT** (tradução padrão da Trilha Vitral).
* Informações práticas da Comunidade Vitral (IPIB São José do Rio Preto): encontros aos domingos (café 30 min antes) e site principal `comunidadevitral.com.br`.

---

## 12. Rodapé Institucional

A mesa está posta. Um caminho simples para caminhar no seu ritmo.
Academia Vitral · IPIB São José do Rio Preto · comunidadevitral.com.br

---

## 13. Documents e Downloads Locais (Estação 1)

| Nº | Documento | Arquivo |
| :-: | :--- | :--- |
| 1 | Mapa da Jornada do Discípulo | `mapa-da-jornada.pdf` |
| 2 | Trilha Vitral (v3.4) — Arquitetura Curricular | `trilha-vitral-v3.4.pdf` |
| 3 | Guia de Transição `1 → 2` | `guia-transicao-1-para-2.pdf` |
| 4 | Guia de Transição `2 → 3` | `guia-transicao-2-para-3.pdf` |
| 5 | Guia de Transição `3 → 4` | `guia-transicao-3-para-4.pdf` |
| 6 | Guia de Transição `4 → 5` | `guia-transicao-4-para-5.pdf` |
| 7 | Guia de Transição Estação 2 (Etapa 1 → 2) | `guia-transicao-etapa-1-para-2.pdf` |
| 8 | Apostila do Facilitador — Estação 1 | `estacao-1-apostila-facilitador.pdf` |
| 9 | Apostila do Facilitador — Estação 2 | `estacao-2-apostila-facilitador.pdf` |
| 10 | Apostila do Facilitador — Estação 4 | `estacao-4-apostila-facilitador.pdf` |

> **Regra de Higiene:** Ignorar completamente quaisquer arquivos ou subpastas contendo `old`.

---

## 14. Critérios de Aceite Binários (Validação do Agente)

Antes de considerar `/estacoes/1-acolhida` concluída, o agente deve responder **SIM** para todos os itens abaixo:

1. **Rota correta:** A página responde em `/estacoes/1-acolhida`? `[SIM / NÃO]`
2. **Acesso aberto:** A página funciona 100% sem login, senha, cadastro ou controle de membros? `[SIM / NÃO]`
3. **Tema e Paleta:** O fundo creme papel (`#F6F2E9`), texto marrom café (`#3D3228`) e destaque em Verde Sálvia (`#8FA876`) estão aplicados? `[SIM / NÃO]`
4. **Regra de Ouro:** Não há barra de progresso obrigatória, gamificação, pontuação ou trava sequencial entre passos? `[SIM / NÃO]`
5. **Nomenclatura dupla:** O rótulo público (`1 · Acolhida`) e o técnico (`Estação 1 — Trilha de Novos`) estão ambos visíveis e claros? `[SIM / NÃO]`
6. **Integridade dos 9 passos:** Todos os 9 passos oficiais (do Passo 1 ao Passo 9) estão listados na ordem correta com links para `/downloads/estacao-1/`? `[SIM / NÃO]`
7. **Materiais de apoio:** A **Apostila do Facilitador** e o **Guia de Transição `1 → 2`** possuem cards e links de download dedicados? `[SIM / NÃO]`
8. **Higiene de arquivos:** Nenhum arquivo ou pasta `old` foi referenciado ou exposto na interface? `[SIM / NÃO]`
9. **Conexão com `/recursos`:** Existem links funcionais para **C.A.F.É.**, **G.A.P.I.S.** e **Mapa da Jornada do Discípulo** em `/recursos`? `[SIM / NÃO]`
10. **Saída para Estação 2:** Existe um CTA claro e acolhedor apontando para `/estacoes/2-caminhada` (`2 · Caminhada`)? `[SIM / NÃO]`
11. **Responsividade mobile-first:** Todos os cards, botões de download e textos têm boa leitura e espaçamento no celular? `[SIM / NÃO]`

---

## 15. Hardening (Production Errors, i18n, Edge Cases)

- **i18n:** Verificar strings localizadas em `/recursos/index.html` e outros assets.
- **Edge cases:** Testar navegação via teclado (anel focus `2px solid --petroleo`), `prefers-reduced-motion`, telas pequenas (< 768px).
- **Performance:** Verificar carregamento de imagens/ícones e otimização CSS.

---

## 16. Navegação Rápida para as Estações

- Faixa bottom (mobile) com links: `Início`, `Jornada`, `Recursos`, `Sobre`, `Theme Toggle`.

---

## 17. Status de Implementação

- [ ] Critério 1–6 confirmados (SIM)
- [ ] Critério 7–11 confirmados (SIM)
- [ ] Critério 8 (Higiene) — verifique arquivos `old`.
- [ ] Critério 9 (Conexão Recursos) — links funcionais.
- [ ] Critério 10 (CTA Estação 2) — presente.
- [ ] Critério 11 (Mobile) — verificar.
- [ ] Hardening completado.

---

**Próximos Passos:**
- [ ] Rodar `/impeccable critique recursos/index.html` (detect já limpo).
- [ ] Rodar `/impeccable design-compact --write` (feito).
- [ ] Rodar `/impeccable init` (agora conduzido — este documento é o resultado).
- [ ] Rodar `/impeccable audit estacoes/1-acolhida` (próximo).
- [ ] Rodar `/critique estacoes/1-acolhida` (varredura UX).
