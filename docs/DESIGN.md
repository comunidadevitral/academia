---
name: Academia de Ensino Vitral
description: Portal da Academia de Ensino da Comunidade Vitral — jornada de discipulado em 5 estações e 3 eixos
colors:
  primary: "#5D4037"
  primary-deep: "#3E2723"
  neutral-bg: "#F6F2E9"
  secondary: "#6D4C41"
  dark: "#2E1B16"
  muted: "#6D4C41"
  border: "#B0A49A"
  light: "#FFFFFF"
  surface-card: "#FCFBF7"
  border-warm: "#E6DDD0"
  accent-estacao-1: "#8FA876"
  accent-luz: "#E8C37D"
  accent-estacao-3: "#7E9EB2"
  accent-estacao-4: "#C97B53"
  accent-estacao-5: "#9E8FB2"
  gema-safira: "#2F5F92"
  gema-esmeralda: "#3F6F5A"
  gema-ambar: "#D99B2B"
  gema-rubi: "#B3493A"
typography:
  display:
    fontFamily: "Montserrat", sans-serif
    fontSize: "clamp(2.1rem, 5vw, 3.6rem)"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.015em"
  heading:
    fontFamily: "Montserrat", sans-serif
    fontSize: "clamp(1.6rem, 3.4vw, 2.4rem)"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  body:
    fontFamily: "Montserrat", sans-serif
    fontSize: "clamp(1.02rem, 1.5vw, 1.15rem)"
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: "0em"
rounded:
  md: "10px"
  pill: "999px"
spacing:
  section: "clamp(3.25rem, 8vw, 6.5rem)"
  space: "clamp(1.25rem, 3.4vw, 2.5rem)"
  maxw: "1120px"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.light}"
    rounded: "{rounded.md}"
    padding: "13px 26px"
  button-primary-hover:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.light}"
    rounded: "{rounded.md}"
    padding: "13px 26px"
---

# Design System: Academia de Ensino Vitral

<!-- impeccable:design-map -->
Name: Academia de Ensino Vitral
Colors: primary #5D4037, primary-deep #3E2723, neutral-bg #F6F2E9, secondary #6D4C41, dark #2E1B16, muted #6D4C41, border #B0A49A, light #FFFFFF, surface-card #FCFBF7, border-warm #E6DDD0, accent-estacao-1 #8FA876, accent-luz #E8C37D (+7 more in the frontmatter)
Fonts: Montserrat (display, heading, body)
Type sizes: display clamp(2.1rem, 5vw, 3.6rem), heading clamp(1.6rem, 3.4vw, 2.4rem), body clamp(1.02rem, 1.5vw, 1.15rem)
Spacing: section clamp(3.25rem, 8vw, 6.5rem), space clamp(1.25rem, 3.4vw, 2.5rem), maxw 1120px
Radius: md 10px, pill 999px
North Star: ** "The Editorial Sanctuary" — A welcoming digital space where seekers find clarity and belonging through a well-organized journey of discipleship, free from technical barriers and performance tracking. The interface embodies the warmth of community and the clari...
Rules:
- The Contrast Rule. Texto principal `#2E1B16` sobre `#FFFFFF` ou `#F6F2E9` cumpre 4.5:1 (WCAG AA).
- The Gems Rule. As gemas são acento, nunca texto corrido.
- The Touch Area Rule. Todos os elementos interativos no mobile possuem área mínima de toque de 48×48dp.
Elevation:
- Shadow SM: --shadow-sm
- Shadow MD: --shadow-md
- Shadow LG: --shadow-lg
- Card em repouso: 0 6px 18px rgba(61, 50, 40, 0.07)
Don't:
- Usar cores fora da paleta oficial sem justificativa documentada
- Usar `--station-1` a `--station-5` ou as gemas como cor de texto (não cumprem WCAG AA para texto)
- Colocar texto branco sobre `--ambar` (`#D99B2B`, 2.4:1) — use `--off-black`
- Deixar texto abaixo de `--small` (0.9rem)
- Criar funcionalidades secundárias que desviem do foco no discipulado
- Ignorar o contraste mínimo 4.5:1 para texto principal sobre fundos claros
- Reintroduzir gradientes animados (`gradient-shift`) ou paletas paralelas (`--station-1..5` do infográfico v3.3)
- Descuidar da ordem tabular: header → conteúdo principal → bottom navigation (no mobile)
Do:
- Usar os tokens de `css/tokens.css`: Petróleo `#5D4037`, Sage `#6D4C41`, Off-black `#2E1B16`, Sage Claro `#EFEBE9`, Border `#B0A49A`
- Aplicar Montserrat em todos os textos, via `var(--font-sans)`
- Usar a tira de 4 gemas (25% cada) como assinatura da marca
- Usar as gemas apenas como acento (tira, círculo do ícone, borda de painel), nunca como cor de texto corrido
- Manter áreas de toque mínimo de 48×48dp em todos os elementos interativos mobile
- Manter anel de foco visível `2px solid --petroleo` com offset `2px` para navegação por teclado
- Respeitar a preferência `prefers-reduced-motion` desativando animações não essenciais
Components (5): Primary Button, Secondary Button, Ghost Button, Navigation, Hero
Full: .impeccable/design-full.md (read a section when you need its detail)
