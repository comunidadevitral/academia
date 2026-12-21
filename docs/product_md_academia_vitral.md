# PRODUCT.md — Academia Vitral (Hub de Formação e Discipulado)

> **Comunidade Vitral — IPIB São José do Rio Preto**  
> **Arquitetura-base:** Trilha Vitral v3.4  
> **Hospedagem:** Cloudflare Pages (Estático + Downloads diretos)  
> **Acesso:** 100% aberto e público (sem login, sem controle de membros, sem banco de dados)

---

## 1. Visão Geral & Propósito do Produto

A **Academia Vitral** é o hub digital centralizador da jornada de discipulado da Comunidade Vitral. Ela substitui a navegação fragmentada em pastas soltas do Google Drive por uma **experiência digital acolhedora, limpa e sem atrito**, onde qualquer pessoa — visitante, membro ou facilitador — encontra o seu próximo passo e baixa as apostilas diretamente.

### A Regra de Ouro (Innegociável)
* **"Trilha, não meta / fila indiana":** O site nunca deve parecer uma plataforma de EAD corporativa com barras de progresso punitivas, gamificação, placares, certificados obrigatórios ou pressão por conclusão.
* **Ciclo da Graça:** Quem é acolhido à mesa volta para puxar a cadeira para o próximo. Pausar e retornar sem culpa faz parte do caminho.
* **Cultura Conciliar IPIB:** Respeito à governança presbiteriana, às crianças como igreja hoje, às assembleias com maturidade e à simplicidade da fé reformada.

---

## 2. Identidade Visual & Conceito: "Tema Café na Mesa"

A marca registrada da Comunidade Vitral é o **café posto na mesa** — lugar de descanso, conversa honesta, ausência de máscaras e hospitalidade sem vitrine. O site inteiro deve transmitir a sensação de entrar em uma **cafeteria acolhedora e silenciosa numa manhã de domingo**.

### Direção de Design (`@vitral_luz_suave`)
* **Atmosfera:** Minimalista, quente, orgânica, tátil (textura sutil de papel creme), sem frieza corporativa e sem excesso de elementos visuais.
* **Paleta de Cores:**
  * **Fundo Principal (Papel Creme):** `#F6F2E9`
  * **Texto Principal & Traços (Marrom Café Escuro):** `#3D3228`
  * **Texto Secundário (Café Suave / Sépia):** `#6E5F52`
  * **Superfícies de Cartões (Creme Claro):** `#FCFBF7` com borda sutil `#E6DDD0`
  * **Eixo 1 — Acolher & Pertencer (Verde Sálvia):** `#8FA876`
  * **Luz / Destaque / Ciclo da Graça (Dourado Luz Solar):** `#E8C37D`
  * **Eixo 3 — Enviar & Multiplicar (Terracota):** `#C97B53`
  * **Apoios Suaves (Azul Calmo / Lilás Suave):** `#7E9EB2` / `#9E8FB2`
* **Tipografia:**
  * **Títulos:** `Montserrat` (Bold / SemiBold) — acolhedora, moderna e legível.
  * **Corpo de Texto & UI:** `Inter` (Regular / Medium) — leitura confortável em telas mobile e desktop.
* **Elementos Visuais / Metáfora:**
  * Cards com cantos levemente arredondados (`rounded-2xl`), espaçamento generoso (*respiro*), ícones lineares suaves (xícara de café, broto, planta, árvore, bacia e toalha, mãos acolhedoras).
  * Microcopy sempre em tom de convite: *"Puxe uma cadeira"*, *"No seu ritmo"*, *"Sem pressa, sem culpa"*.

---

## 3. Público-Alvo & Personas (Sem Separação por Login)

1. **Visitante / Quem Chega Agora:** Quer entender rapidamente o que é a Trilha Vitral sem jargões teológicos pesados. Precisa de uma porta de entrada leve (no tom do *Mapa da Jornada do Discípulo*).
2. **Discípulo em Caminhada:** Já está em um Pequeno Grupo (PG) e quer baixar a apostila do passo atual ou consultar ferramentas práticas como **C.A.F.É.** e **G.A.P.I.S.**
3. **Facilitador / Liderança / Conselho:** Precisa de acesso rápido e organizado às **Apostilas do Facilitador**, aos **Guias de Transição** (`1→2`, `2→3`, `3→4`, `4→5`) e ao **Termômetro do Ritmo (Sinal Verde)**.

---

## 4. Arquitetura de Informação & Rotas

```text
/                         → Home (A Mesa Posta / Mapa da Jornada do Discípulo)
/estacao-1                → 1 · Acolhida (Trilha de Novos — 9 passos)
/estacao-2                → 2 · Caminhada (Praticando o Caminho — 17 passos)
/estacao-3                → 3 · Raízes (Fundamentos da Fé — 8 passos)
/estacao-4                → 4 · Serviço (Serviço & Gestão — 4 frentes)
/estacao-5                → 5 · Cuidado (Multiplicação & Envio — 5 passos)
/recursos                 → Hub de Recursos Diversos (C.A.F.É., G.A.P.I.S., Sinal Verde, Guias)
```

### Detalhamento de Cada Página

#### `/` — Home ("A Mesa Posta")
* **Hero Section:** Título acolhedor (*"A mesa está posta. Um caminho simples para caminhar no seu ritmo."*), subtítulo curto apresentando a Academia Vitral (IPIB São José do Rio Preto) e CTA duplo: *"Conhecer as 5 Estações"* e *"Acessar Recursos"*.
* **Bloco "O que esta jornada NÃO é":** 4 cards leves (Não é obrigatório, Não é curso acadêmico, Não é só para especialistas, Não é um fim em si mesmo).
* **Visão Geral das 5 Estações (Grid/Trilha visual):** Cartões padronizados exibindo:
  * Rótulo público (`1 · Acolhida`) + nome técnico discreto (`Trilha de Novos`)
  * Pergunta-chave (*Quem sou eu?*, *Como vivo?*, *O que creio?*, *Como sirvo?*, *Como cuido?*)
  * Quantidade de passos/frentes e botão para entrar na estação.
* **Rodapé:** Frase-assinatura (*"Venha como você está. O vitral tem espaço para você. A luz continua passando."*), informações de encontro (domingos, café antes do culto) e link para o site principal `comunidadevitral.com.br`.

#### `/estacao-1` até `/estacao-5` — Páginas das Estações
Cada página de estação deve seguir uma estrutura limpa e previsível:
1. **Cabeçalho da Estação:** Cor do Eixo correspondente, Rótulo Público + Técnico, Pergunta-Chave, Fruto/Dimensão (*Filho*, *Servo*, *Mordomo*, *Mordomo na Casa*, *Multiplicador*) e resumo em 2 linhas.
2. **Lista de Passos / Frentes:** Cards ou tabela limpa com número, título oficial, foco em 1 linha e botão de **Download direto da apostila** (PDF/MD).
3. **Bloco de Apoio para Facilitadores:** Card discreto com link para download da *Apostila do Facilitador* (quando aplicável) e o **Guia de Transição** para a próxima estação (`1→2`, `2→3`, `3→4`, `4→5`).
4. **Navegação entre Estações:** Botões *"Estação Anterior"* e *"Próxima Estação"* no rodapé da página.

**Conteúdo Exato das 5 Estações (Trilha Vitral v3.4):**
* **Estação 1 (`1 · Acolhida` — Trilha de Novos | 9 passos):**
  1. Quem Somos e Como Caminhamos Juntos
  2. Quem Somos Diante de Deus
  3. A Segurança da Fé
  4. O Ritmo da Vida com Deus
  5. Seu Lugar no Vitral
  6. Os Sinais da Caminhada
  7. Fazer Parte da Família
  8. Celebração e Envio
  9. Preparação para a Membresia (IPIB, 5 Solas, Mordomia)
  * *Extras:* Apostila do Facilitador + Guia de Transição `1 → 2`.
* **Estação 2 (`2 · Caminhada` — Praticando o Caminho | 17 passos em 2 etapas):**
  * *Etapa 1 — Fundação (Passos 1 a 8):* O Convite para ser Aprendiz; A Formação que Começa em Deus; O Caminho da Transformação; As Práticas que nos Formam; Dor e Sofrimento; Cura do Pecado; Minha Regra de Vida; Vida em Comunidade.
  * *Etapa 2 — As 9 Práticas (Passos 9 a 17):* Descanso; Oração; Jejum; Silêncio; Generosidade; Meditação (Leitura Orante); Comunidade; Serviço; Testemunho.
  * *Nota:* Destacar a integração contínua com **C.A.F.É.** e **G.A.P.I.S.**
  * *Extras:* Guia de Transição Etapa 1→2, Apostila do Facilitador + Guia de Transição `2 → 3`.
* **Estação 3 (`3 · Raízes` — Fundamentos da Fé | 8 passos):**
  1. A Revelação de Deus
  2. A Trindade e a Soberania de Deus
  3. Criação, Queda e Pecado
  4. A Pessoa e Obra de Cristo
  5. A Obra do Espírito Santo
  6. Salvação e Vida Cristã
  7. A Igreja e os Sacramentos
  8. Esperança e Consumação
  * *Extras:* Guia de Transição `3 → 4`.
* **Estação 4 (`4 · Serviço` — Serviço & Gestão | 4 passos / 4 frentes):**
  1. Acolhimento
  2. Logística
  3. Experiência
  4. Ensino, Membresia e Governança na IPIB *(incluindo Crianças como igreja hoje e Assembleias com maturidade)*
  * *Extras:* Apostila do Facilitador + Guia de Transição `4 → 5`.
* **Estação 5 (`5 · Cuidado` — Multiplicação & Envio | 5 passos):**
  1. Esperança & Cidade (Consumação)
  2. Sua Casa e Trabalho como Mesa
  3. A Arte de Sustentar uma Mesa (PG)
  4. Passando o Bastão (Mentoria & 5:1)
  5. Cuidando de Quem Cuida (Limites & Governança)

#### `/recursos` — Hub de Recursos Diversos
Inspirado em uma navegação simples de cartões (semelhante a um diretório de ferramentas de mesa):
* **C.A.F.É.** (Coração, Alma, Força, Entendimento) — guia rápido de check-in e equilíbrio.
* **G.A.P.I.S.** — modelo prático de oração no cotidiano/trânsito.
* **Termômetro do Ritmo (Sinal Verde / Amarelo / Vermelho)** — checklist leve de prevenção de exaustão para quem serve ou facilita.
* **Todos os Guias de Transição** (`1→2`, `2→3`, `3→4`, `4→5`) agrupados para download rápido.
* **Documentos Mestres:** Download do *Mapa da Jornada do Discípulo* e referência à *Trilha Vitral v3.4*.

---

## 5. Requisitos Técnicos & Estrutura de Arquivos

* **Stack Recomendada:** HTML5 + Tailwind CSS + JavaScript Vanilla leve (ou Astro / Next.js static export), gerando **site 100% estático** para deploy direto no **Cloudflare Pages**.
* **Zero Backend:** Não usar banco de dados, autenticação, cookies de rastreamento ou formulários complexos.
* **Performance & Acessibilidade:**
  * Mobile-first (muitos membros acessarão pelo celular durante o café ou o PG).
  * Contraste mínimo WCAG AA entre texto marrom café (`#3D3228`) e fundo creme (`#F6F2E9`).
  * Carregamento instantâneo via CDN da Cloudflare.
* **Organização de Pastas Sugerida:**
```text
academia-vitral/
├── index.html                  # Home (A Mesa Posta / Mapa da Jornada)
├── recursos/
│   └── index.html              # Hub /recursos (C.A.F.É., G.A.P.I.S., Sinal Verde, Guias)
├── estacao-1/index.html        # 1 · Acolhida
├── estacao-2/index.html        # 2 · Caminhada
├── estacao-3/index.html        # 3 · Raízes
├── estacao-4/index.html        # 4 · Serviço
├── estacao-5/index.html        # 5 · Cuidado
└── downloads/                  # Arquivos PDF/MD servidos direto pelo Cloudflare Pages
    ├── mapa-da-jornada.pdf
    ├── trilha-vitral-v3.4.pdf
    ├── transicoes/
    ├── estacao-1/
    ├── estacao-2/
    ├── estacao-3/
    ├── estacao-4/
    └── estacao-5/
```

---

## 6. Critérios de Aceite (Checklist para o Agente Desenvolvedor)

- [ ] Todas as páginas usam a paleta **Tema Café / `@vitral_luz_suave`** (`#F6F2E9`, `#3D3228`, `#8FA876`, `#E8C37D`, `#C97B53`).
- [ ] Nenhum elemento de gamificação, login, controle de membros ou "barra de conclusão obrigatória" foi adicionado.
- [ ] Todas as 5 estações exibem claramente o **rótulo público** (`1 · Acolhida` a `5 · Cuidado`) e o **rótulo técnico** correspondente.
- [ ] A página `/recursos` centraliza **C.A.F.É.**, **G.A.P.I.S.**, **Sinal Verde**, os **4 Guias de Transição** e os documentos mestres.
- [ ] Todos os botões de download apontam para a pasta local `/downloads/...` com atributos `download` configurados e tratamento limpo para arquivos que ainda serão subidos.
- [ ] Layout responsivo, leve e agradável tanto no celular quanto no desktop.
- [ ] Tom de voz acolhedor, sem jargões excludentes, fiel à assinatura: *"ver `docs/project_guidelines_md_academia_vitral.md` (fonte única da frase)"*