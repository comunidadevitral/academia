import re

# sobre/index.html
s = open('sobre/index.html').read()
m = re.search(r'(<section class="hero".*?</section>)', s, re.S)
if m:
    old_block = m.group(1)
    new_block = '''<section class="hero">
      <div class="container" style="text-align: center;">
        <span class="hero-eyebrow">Sobre a Academia Vitral</span>
        <h1>Sobre a Academia Vitral</h1>
        <p class="hero-subtitle">O hub digital da jornada de discipulado da Comunidade Vitral — IPIB São José do Rio Preto.</p>
      </div>
    </section>'''
    s = s.replace(old_block, new_block)
    open(f,'w').write(s)
    print('sobre updated')
else:
    print('not found')

# index.html
s = open('index.html').read()
m = re.search(r'(<section class="hero".*?</section>)', s, re.S)
if m:
    old_block = m.group(1)
    new_block = '''<section class="hero" style="background: var(--bg-cream); padding: var(--space-2xl) 0 var(--space-xl); text-align: center;">
      <span class="hero-eyebrow">🧭 Trilha de Novos</span>
      <p class="hero-destino">Trilha de Novos</p>
      <p class="hero-formula">SER + FAZER + SABER</p>
      <p class="hero-iconos" aria-hidden="true">❤️ + 🖐️ + 🧠</p>
      <a href="#trilhas" class="btn btn-hero">Começar a caminhada</a>
      <h1>Trilha de Novos</h1>
      <p class="hero-subtitle">9 passos · Identidade e Pertencimento</p>
    </section>'''
    s = s.replace(old_block, new_block)
    open(f,'w').write(s)
    print('index.html hero updated')
else:
    print('not found')

# recursos/index.html
s = open('recursos/index.html').read()
m = re.search(r'(<section class="hero".*?</section>)', s, re.S)
if m:
    old_block = m.group(1)
    new_block = '''<section class="hero">
    <div class="container" style="text-align: center;">
      <span class="hero-eyebrow">Recursos & Apoios</span>
      <h1>A Academia Vitral — Estante de Apoio</h1>
      <p class="hero-subtitle">Ferramentas simples, guias de transição e documentos de apoio para o seu dia a dia, para o PG e para quem facilita a mesa.</p>
    </section>'''
    s = s.replace(old_block, new_block)
    open(f,'w').write(s)
    print('recursos updated')
else:
    print('not found')

# sobre/index.html
s = open('sobre/index.html').read()
m = re.search(r'(<section class="hero".*?</section>)', s, re.S)
if m:
    old_block = m.group(1)
    new_block = '''<section class="hero">
      <div class="container" style="text-align: center;">
        <span class="hero-eyebrow">Sobre a Academia Vitral</span>
        <h1>Sobre a Academia Vitral</h1>
        <p class="hero-subtitle">O hub digital da jornada de discipulado da Comunidade Vitral — IPIB São José do Rio Preto.</p>
      </div>
    </section>'''
    s = s.replace(old_block, new_block)
    open(f,'w').write(s)
    print('sobre updated')
else:
    print('not found')

# estacoes/1-acolhida/index.html
s = open('estacoes/1-acolhida/index.html').read()
m = re.search(r'(<section class="hero".*?</section>)', s, re.S)
if m:
    old_block = m.group(1)
    new_block = '''<section class="hero" style="background: var(--bg-cream); padding: var(--space-2xl) 0 var(--space-xl); text-align: center;">
      <span class="hero-eyebrow">🌱 Trilha de Novos</span>
      <p class="hero-destino">Trilha de Novos</p>
      <p class="hero-formula">SER + FAZER + SABER</p>
      <p class="hero-iconos" aria-hidden="true">❤️ + 🖐️ + 🧠</p>
      <a href="/estacoes/1-acolhida" class="btn btn-hero">Começar a caminhada</a>
      <h1>Trilha de Novos</h1>
      <p class="hero-subtitle">9 passos · Identidade e Pertencimento</p>
    </section>'''
    s = s.replace(old_block, new_block)
    open(f,'w').write(s)
    print('estacoes/1-acolhida updated')
else:
    print('not found')

# estacoes/2-caminhada/index.html
s = open('estacoes/2-caminhada/index.html').read()
m = re.search(r'(<section class="hero".*?</section>)', s, re.S)
if m:
    old_block = m.group(1)
    new_block = '''<section class="hero" style="background: var(--bg-cream); padding: var(--space-2xl) 0 var(--space-xl); text-align: center;">
      <span class="hero-eyebrow">🌿 Praticando o Caminho</span>
      <p class="hero-destino">Praticando o Caminho</p>
      <p class="hero-formula">SER + FAZER + SABER</p>
      <p class="hero-iconos" aria-hidden="true">❤️ + 🖐️ + 🧠</p>
      <a href="/estacoes/2-caminhada" class="btn btn-hero">Acessar Trilha</a>
      <h1>Praticando o Caminho</h1>
      <p class="hero-subtitle">17 passos · Práticas e Caráter</p>
    </section>'''
    s = s.replace(old_block, new_block)
    open(f,'w').write(s)
    print('estacoes/2-caminhada updated')
else:
    print('not found')

# estacoes/3-raizes/index.html
s = open('estacoes/3-raizes/index.html').read()
m = re.search(r'(<section class="hero".*?</section>)', s, re.S)
if m:
    old_block = m.group(1)
    new_block = '''<section class="hero" style="background: var(--bg-cream); padding: var(--space-2xl) 0 var(--space-xl); text-align: center;">
      <span class="hero-eyebrow">🌳 Fundamentos da Fé</span>
      <p class="hero-destino">Fundamentos da Fé</p>
      <p class="hero-formula">SER + FAZER + SABER</p>
      <p class="hero-iconos" aria-hidden="true">❤️ + 🧠 + 📖</p>
      <a href="/estacoes/3-raizes" class="btn btn-hero">Acessar Trilha</a>
      <h1>Fundamentos da Fé</h1>
      <p class="hero-subtitle">8 passos · Compreensão e Fundamentação</p>
    </section>'''
    s = s.replace(old_block, new_block)
    open(f,'w').write(s)
    print('estacoes/3-raizes updated')
else:
    print('not found')

# estacoes/4-servico/index.html
s = open('estacoes/4-servico/index.html').read()
m = re.search(r'(<section class="hero".*?</section>)', s, re.S)
if m:
    old_block = m.group(1)
    new_block = '''<section class="hero" style="background: var(--bg-cream); padding: var(--space-2xl) 0 var(--space-xl); text-align: center;">
      <span class="hero-eyebrow">🌿 Terracota</span>
      <p class="hero-destino">Terracota — Eixo 3</p>
      <p class="hero-formula">SER + FAZER + SABER</p>
      <p class="hero-iconos" aria-hidden="true">❤️ + 🧠 + 🤝</p>
      <a href="/estacoes/4-servico" class="btn btn-hero">Acessar Trilha</a>
      <h1>Serviço & Gestão</h1>
      <p class="hero-subtitle">4 frentes · Acolhimento, Logística, Experiência e Ensino/Membresia/Governança na IPIB</p>
    </section>'''
    s = s.replace(old_block, new_block)
    open(f,'w').write(s)
    print('estacoes/4-servico updated')
else:
    print('not found')

# estacoes/5-cuidado/index.html
s = open('estacoes/5-cuidado/index.html').read()
m = re.search(r'(<section class="hero".*?</section>)', s, re.S)
if m:
    old_block = m.group(1)
    new_block = '''<section class="hero" style="background: var(--bg-cream); padding: var(--space-2xl) 0 var(--space-xl); text-align: center;">
      <span class="hero-eyebrow">🌳 Cuidado</span>
      <p class="hero-destino">Cuidado</p>
      <p class="hero-formula">SER + FAZER + SABER</p>
      <p class="hero-iconos" aria-hidden="true">❤️ + 🖐️ + 🧠</p>
      <a href="/estacoes/5-cuidado" class="btn btn-hero">Acessar Trilha</a>
      <h1>Multiplicação & Envio</h1>
      <p class="hero-subtitle">5 passos · Multiplicação e Envio</p>
    </section>'''
    s = s.replace(old_block, new_block)
    open(f,'w').write(s)
    print('estacoes/5-cuidado updated')
PYEOF