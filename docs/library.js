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
  'ai-agent-engineering':['bot',295,'AI Agent Engineering','Build AI agents with tool calling, multi-agent orchestration, and evaluation workflows.'],
  'backend-development':['server',252,'Backend Development','Design APIs, build backend services, and handle errors across server frameworks.'],
  'browser-extensions':['puzzle',155,'Browser Extensions','Build, test, and publish extensions for Chrome, Firefox, Edge, and Safari.'],
  'clean-code':['sparkles',55,'Clean Code','Simplify complex functions, remove dead code, and keep naming consistent.'],
  'cli-development':['square-terminal',280,'CLI Development','Build command-line tools with subcommands, argument parsing, and clear output.'],
  'code-review':['git-pull-request',350,'Code Review','Review changes for bugs, security risks, and breaking changes before merging.'],
  cpp:['code-xml',245,'C++'], 'data-engineering':['layers',235], 'database-design':['database',170],
  'document-processing':['file-text',50], documentation:['book-open',155,'Documentation'],
  dotnet:['brackets',300,'.NET'], flutter:['smartphone',245,'Flutter'], 'game-design':['gamepad-2',310],
  'git-workflow':['git-branch',40], golang:['code-xml',215,'Go'], 'i18n-localization':['languages',165],
  'llm-inference-and-post-training':['cpu',310], 'machine-learning':['brain',300,'Machine Learning'],
  'mt5-skill':['chart-no-axes-combined',210,'MetaTrader 5 Plugins'], networking:['network',230],
  node:['blocks',150,'Node.js'], 'nuxt-pwa':['globe',170,'Nuxt PWA'], perl:['code-xml',240,'Perl'],
  'product-strategy':['briefcase-business',55,'Product Strategy'], python:['code-xml',250,'Python'],
  screenshot:['camera',245,'Screenshot Capture'], seo:['scan-search',160,'SEO'],
  'software-architecture':['blocks',245,'Software Architecture'], 'systematic-debugging':['bug',30],
  typescript:['code-xml',260,'TypeScript'], 'unit-testing-patterns':['check',160,'Unit Testing Patterns'],
  'ux-research':['microscope',340,'UX Research'], 'video-production':['video',335],
  'web-workers':['cpu',255,'Web Workers']
}
for (const item of catalog) {
  const [icon,hue,name,summary] = (item.kind === 'skill' && skills[item.name]) || styles[item.cat]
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
    card.querySelector('strong').textContent = item.label
    card.querySelector('.summary').textContent = item.summary
    card.querySelector('.tag').textContent = categories[item.cat]
    card.onclick = () => showItem(item)
    return card
  })
  results.replaceChildren(...cards)
  $('#empty').hidden = items.length > 0
  $('#status').textContent = items.length+' '+kind+(items.length === 1 ? '' : 's')+' found'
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
    ['References',item.subs?.join(', ')],['Related',item.related?.join(', ')]
  ]) {
    if (!value) continue
    const title = document.createElement('h3')
    title.textContent = label
    const content = document.createElement('p')
    content.textContent = value
    metadata.append(title,content)
  }
  detail.showModal()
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
$('#clear').onclick = () => {
  query.value = category.value = ''
  render()
  query.focus()
}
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
const command = $('#command')
segment('#methods', index => {
  command.textContent = commands[index]
  copyLabel.textContent = 'Copy command'
})
$('#install').onclick = () => {
  $('#methods button').click()
  setup.showModal()
}
$('#copy').onclick = async () => {
  const value = command.textContent
  try {
    await navigator.clipboard.writeText(value)
    if (value === command.textContent) copyLabel.textContent = 'Copied'
  } catch {
    const range = document.createRange()
    range.selectNodeContents(command)
    getSelection().removeAllRanges()
    getSelection().addRange(range)
    copyLabel.textContent = 'Use your device’s Copy action'
  }
}
updateTheme()
render()
