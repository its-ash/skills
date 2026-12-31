const $ = selector => document.querySelector(selector)
const catalog = JSON.parse($('#skills-data').textContent)
const categories = {
  backend:'Backend', 'data-ai':'Data & AI', design:'Design', devops:'DevOps',
  frontend:'Frontend', marketing:'Marketing', mobile:'Mobile', productivity:'Productivity',
  research:'Research', security:'Security', writing:'Writing'
}
const styles = {
  backend:['server',255], 'data-ai':['bot',295], design:['palette',345], devops:['cloud',230],
  frontend:['code-xml',205], marketing:['chart-no-axes-combined',170], mobile:['smartphone',215],
  productivity:['workflow',55], research:['microscope',300], security:['shield',25], writing:['pen-line',150]
}
const skills = {
  "ai":["bot",295,"AI, ML & LLM Systems"],
  "architect":["blocks",245,"Software Architecture"],
  "auto":["workflow",285,"Auto Orchestrator"],
  "backend":["server",252,"Backend & Realtime Systems"],
  "browser":["puzzle",155,"Browser, Scraping & Capture"],
  "chief-of-staff":["briefcase-business",45,"Chief of Staff"],
  "cli":["square-terminal",280,"CLI Development"],
  "cpp":["code-xml",245,"Modern C++"],
  "data":["layers",235,"Data Engineering"],
  "database":["database",170,"Database Design"],
  "debug":["bug",30,"Systematic Debugging"],
  "design":["palette",345,"UI/UX Design & Research"],
  "devops":["cloud",230,"DevOps, IaC & SRE"],
  "docs":["book-open",155,"Docs & Spec Miner"],
  "documentation":["book-open",155,"Living Documentation"],
  "documents":["file-text",50,"Document Processing"],
  "dotnet":["brackets",300,".NET, C# & F#"],
  "flutter":["smartphone",245,"Flutter & Dart"],
  "frontend":["monitor",205,"Web Frontend & Workers"],
  "fullstack":["layers",215,"Fullstack Development"],
  "game-design":["gamepad-2",310,"Game Design"],
  "git":["git-branch",40,"Git & Open-Source Workflow"],
  "go":["code-xml",215,"Go"],
  "harmonyos":["smartphone",195,"HarmonyOS & ArkTS"],
  "healthcare":["shield",165,"Healthcare, HIPAA & FHIR"],
  "i18n":["languages",165,"Internationalization (i18n)"],
  "java":["code-xml",25,"Java, Spring Boot & Quarkus"],
  "kotlin":["smartphone",275,"Kotlin, Android & KMP"],
  "mt5":["chart-no-axes-combined",210,"MetaTrader 5, LP Bridge & Forex CRM"],
  "network":["network",230,"Networking & Homelab"],
  "payments":["briefcase-business",150,"Payments & Fintech Ledgers"],
  "perl":["code-xml",240,"Modern Perl"],
  "php":["server",265,"PHP & Laravel"],
  "product":["briefcase-business",55,"Product Strategy & BA"],
  "python":["code-xml",250,"Python"],
  "react":["code-xml",200,"React, Next.js & Expo"],
  "refactor":["sparkles",55,"Clean Code & Refactoring"],
  "research":["microscope",300,"Deep Research & OSINT"],
  "review":["git-pull-request",350,"Code Review & PR Gate"],
  "ruby":["server",10,"Ruby & Rails"],
  "rust":["cpu",35,"Rust"],
  "security":["shield",25,"Security & Code/Server Audit"],
  "seo":["scan-search",160,"SEO, GEO, CRO & Content"],
  "supply-chain":["workflow",185,"Supply Chain Operations"],
  "swift":["smartphone",20,"Swift, SwiftUI & macOS/iOS"],
  "testing":["check",160,"Testing & E2E Patterns"],
  "typescript":["code-xml",260,"TypeScript & Zod"],
  "video":["video",335,"Video Production"],
  "vue":["globe",155,"Vue 3.6, Nuxt 4 & Native PWA"],
  "web-quality":["chart-no-axes-combined",180,"Web Quality & Performance"],
  "web3":["shield",270,"Web3 & Smart Contract Security"]
}
for (const item of catalog) {
  const [icon,hue,name,summary] = ((item.kind === 'skill' || item.kind === 'agent') && skills[item.name]) || styles[item.cat]
  item.icon = icon
  item.hue = hue
  item.label = name || item.title.replace(/ \((agent|command)\)$/i,'')
  item.summary = summary || item.desc
  item.keywords = [item.name,item.label,item.title,item.desc,item.triggers,categories[item.cat],...(item.subs || [])].join(' ').toLowerCase()
}
catalog.sort((a,b) => a.name.localeCompare(b.name))
const query = $('#query')
const category = $('#category')
const results = $('#results')
const setup = $('#setup')
const detail = $('#detail')
let kind = 'skill'

function segment(selector, onSelect) {
  const buttons = [...document.querySelectorAll(selector+' button')]
  buttons.forEach((button,index) => {
    button.onclick = () => {
      buttons.forEach(other => other.setAttribute('aria-pressed', other === button))
      onSelect(index,button)
    }
  })
}
function render() {
  const terms = query.value.trim().toLowerCase().split(/\s+/)
  const items = catalog.filter(item => item.kind === kind &&
    (!category.value || item.cat === category.value) &&
    terms.every(term => item.keywords.includes(term)))
  if (query.value.trim()) {
    const phrase = terms.join(' ')
    const rank = item => {
      const title = item.label.toLowerCase()
      if (title === phrase || item.name === phrase) return 0
      if (title.startsWith(phrase)) return 1
      return terms.every(term => title.includes(term)) ? 2 : 3
    }
    items.sort((a,b) => rank(a) - rank(b))
  }
  const cards = items.map(item => {
    const card = $('#card').content.firstElementChild.cloneNode(true)
    card.querySelector('use').setAttribute('href','#i-'+item.icon)
    card.style.setProperty('--h',item.hue)
    card.querySelector('.card-title').textContent = item.label
    card.querySelector('.summary').textContent = item.summary
    card.querySelector('.tag').textContent = categories[item.cat]
    card.onclick = () => showItem(item)
    return card
  })
  results.replaceChildren(...cards)
  $('#empty').hidden = items.length > 0
  const countText = items.length+' '+kind+(items.length === 1 ? '' : 's')
  $('#status').textContent = countText+' found'
  const filtered = Boolean(query.value.trim() || category.value)
  $('#meta-count').textContent = filtered ? countText+' matching' : countText
  $('#meta-clear').hidden = !filtered
}
function showItem(item) {
  $('#detail .tag').textContent = categories[item.cat]
  $('#name').textContent = item.label
  $('#description').textContent = item.desc
  $('#source').href = item.url
  const metadata = $('#metadata')
  metadata.replaceChildren()
  for (const [label,value] of [
    ['File',item.path],['Usage',item.usage],
    ['Triggers',item.auto && item.triggers?.replaceAll('_',' ')],
    ['References',item.subs?.join(', ')]
  ]) {
    if (!value) continue
    const title = document.createElement('h3')
    title.textContent = label
    const content = document.createElement('p')
    content.textContent = value
    metadata.append(title,content)
  }
  if (item.related?.length) {
    const title = document.createElement('h3')
    title.textContent = 'Related'
    const chips = document.createElement('div')
    chips.className = 'chip-list'
    for (const relName of item.related) {
      const target = catalog.find(x => x.name === relName && x.kind === 'skill')
      if (target) {
        const btn = document.createElement('button')
        btn.className = 'chip'
        btn.textContent = target.label
        btn.onclick = () => showItem(target)
        chips.append(btn)
      } else {
        const span = document.createElement('span')
        span.className = 'chip'
        span.textContent = relName
        chips.append(span)
      }
    }
    metadata.append(title,chips)
  }
  if (!detail.open) detail.showModal()
  detail.scrollTop = 0
}
for (const [key,label] of Object.entries(categories)) category.add(new Option(label,key))
for (const button of document.querySelectorAll('#kinds button')) {
  button.querySelector('span').textContent = catalog.filter(item => item.kind === button.dataset.kind).length
}
segment('#kinds', (_,button) => {
  kind = button.dataset.kind
  query.placeholder = 'Search '+kind+'s…'
  render()
})
segment('#views', index => results.classList.toggle('list',index === 1))
query.oninput = category.onchange = render
const resetFilters = () => {
  query.value = category.value = ''
  render()
  query.focus()
}
$('#clear').onclick = $('#meta-clear').onclick = resetFilters
document.addEventListener('keydown', event => {
  if (event.key === '/' && !event.metaKey && !event.ctrlKey && !event.altKey &&
      !detail.open && !setup.open && event.target !== query) {
    event.preventDefault()
    query.focus()
  }
})
const scheme = matchMedia('(prefers-color-scheme: dark)')
function updateTheme() {
  const current = document.documentElement.style.colorScheme || (scheme.matches ? 'dark' : 'light')
  $('#theme use').setAttribute('href', current === 'dark' ? '#i-sun' : '#i-moon')
  $('#theme').setAttribute('aria-pressed',current === 'dark')
  return current
}
scheme.onchange = updateTheme
$('#theme').onclick = () => {
  const next = updateTheme() === 'dark' ? 'light' : 'dark'
  document.documentElement.style.colorScheme = next
  updateTheme()
  try { localStorage.setItem('theme',next) } catch {}
}
const commands = [
  'git clone https://github.com/its-ash/skills.git ~/skills && cd ~/skills && ./setup.sh --overwrite',
  'cd ~/skills && git pull --ff-only && ./setup.sh --overwrite',
  'cd ~/skills && ./setup.sh --status'
]
const copyLabel = $('#copy span')
const copyIcon = $('#copy use')
const command = $('#command')
segment('#methods', index => {
  command.textContent = commands[index]
  copyLabel.textContent = 'Copy command'
  copyIcon.setAttribute('href','#i-copy')
})
const openSetup = () => {
  $('#methods button').click()
  setup.showModal()
}
$('#install').onclick = $('#install-nav').onclick = openSetup
$('#copy').onclick = async () => {
  const value = command.textContent
  try {
    await navigator.clipboard.writeText(value)
    if (value === command.textContent) {
      copyLabel.textContent = 'Copied'
      copyIcon.setAttribute('href','#i-check')
    }
  } catch {
    const range = document.createRange()
    range.selectNodeContents(command)
    getSelection().removeAllRanges()
    getSelection().addRange(range)
    copyLabel.textContent = 'Use your device’s Copy action'
  }
}
let quickTimer
$('#quick-copy').onclick = async () => {
  const useEl = $('#quick-copy use')
  try {
    await navigator.clipboard.writeText(commands[0])
    useEl.setAttribute('href','#i-check')
    clearTimeout(quickTimer)
    quickTimer = setTimeout(() => useEl.setAttribute('href','#i-copy'), 1800)
  } catch {
    openSetup()
  }
}
updateTheme()
render()
