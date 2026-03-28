import json
import re

with open('extracted_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

with open('webvisual/nativybernotes/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Replace the Nav
nav_old = """        <div class="hidden md:flex items-center gap-6 text-sm text-gray-400">
          <a href="#modules" class="hover:text-teal-400 transition-colors">Modules</a>
          <a href="linuxforhackers/index.html" class="hover:text-cyan-400 transition-colors font-medium text-cyan-500/70">Linux for Hackers</a>
          <a href="challenges.html" class="hover:text-teal-400 transition-colors">Challenges</a>
          <a href="notes.html" class="hover:text-teal-400 transition-colors">Notes</a>
          <a href="assignments.html" class="hover:text-teal-400 transition-colors">Assignments</a>
          <a href="#about" class="hover:text-teal-400 transition-colors">About</a>
          <a href="quiz.html" class="px-4 py-1.5 rounded-full bg-teal-500/10 border border-teal-500/30 text-teal-400 hover:bg-teal-500/20 transition-all font-medium">Practice Quiz</a>
        </div>"""

nav_new = """        <div class="hidden md:flex items-center gap-6 text-sm text-gray-400">
          <a href="#modules" class="hover:text-teal-400 transition-colors">Dashboard</a>
          <a href="linuxforhackers/index.html" class="hover:text-cyan-400 transition-colors font-medium text-cyan-500/70">Linux for Hackers</a>
          <a href="../iptool/index.html" class="hover:text-teal-400 transition-colors">IP Tool</a>
          <a href="#about" class="hover:text-teal-400 transition-colors">About</a>
          <a href="quiz.html" class="px-4 py-1.5 rounded-full bg-teal-500/10 border border-teal-500/30 text-teal-400 hover:bg-teal-500/20 transition-all font-medium">Practice Quiz</a>
        </div>"""
html = html.replace(nav_old, nav_new)

# 2. Replace the Modules Section
mod_start = '  <!-- Modules section -->\n  <section id="modules" class="py-24 px-4">'
mod_end = '<!-- Master Quiz CTA -->'

modules_old = html[html.find(mod_start):html.find(mod_end)]

modules_new = """  <!-- Modules section -->
  <section id="modules" class="py-24 px-4">
    <div class="max-w-7xl mx-auto">
      <div class="text-center mb-12">
        <span class="text-teal-400 text-sm font-mono uppercase tracking-widest">Dashboard</span>
        <h2 class="text-4xl sm:text-5xl font-black text-white mt-3 mb-4">Course <span class="text-teal-400">Content</span></h2>
        <p class="text-gray-500 max-w-xl mx-auto">Explore all resources extracted directly from our course documents. Filter by category to find what you need.</p>
      </div>

      <!-- Tabs -->
      <div class="flex flex-wrap items-center justify-center gap-4 mb-12" id="module-tabs">
        <button data-tab="All" class="filter-btn px-6 py-2 rounded-full font-bold transition-all bg-teal-500/20 text-teal-400 border border-teal-500/50">Random / All</button>
        <button data-tab="Notes" class="filter-btn px-6 py-2 rounded-full font-bold transition-all glass text-gray-400 hover:text-white border-transparent">Notes</button>
        <button data-tab="Labs" class="filter-btn px-6 py-2 rounded-full font-bold transition-all glass text-gray-400 hover:text-white border-transparent">Labs</button>
        <button data-tab="Assignments" class="filter-btn px-6 py-2 rounded-full font-bold transition-all glass text-gray-400 hover:text-white border-transparent">Assignments</button>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6" id="modules-container">
        <!-- Injected via JS -->
      </div>

      """

html = html.replace(modules_old, modules_new)

# 3. Inject JS logic before </body>
script_tag = "</body>"
json_str = json.dumps(data)

js_logic = f"""
  <script>
    const contentData = {json_str};
    const container = document.getElementById('modules-container');
    const tabs = document.querySelectorAll('.filter-btn');

    function renderCards(items) {{
      container.innerHTML = '';
      items.forEach((item, index) => {{
        let colorTheme = 'teal';
        if(item.category === 'Labs') colorTheme = 'cyan';
        if(item.category === 'Assignments') colorTheme = 'purple';

        let tagsHtml = item.tags.map(tag => 
          `<span class="text-xs bg-dark-600 border border-gray-700 text-gray-400 px-2 py-0.5 rounded font-mono">${{tag.toUpperCase()}}</span>`
        ).join('');

        const card = document.createElement('a');
        card.href = item.url;
        card.className = `module-card glass-card rounded-2xl p-6 block group neon-border`;
        card.style.animation = `float 6s ease-in-out infinite`;
        card.style.animationDelay = `${{index * 0.2}}s`;
        
        card.innerHTML = `
          <div class="flex items-start justify-between mb-4">
            <div class="w-12 h-12 rounded-xl bg-gradient-to-br from-${{colorTheme}}-500/20 to-${{colorTheme}}-600/10 border border-${{colorTheme}}-500/30 flex items-center justify-center text-2xl">${{item.icon}}</div>
            <span class="text-xs font-mono text-${{colorTheme}}-400 bg-${{colorTheme}}-400/10 px-2 py-1 rounded-full border border-${{colorTheme}}-400/20">${{item.category.toUpperCase()}}</span>
          </div>
          <h3 class="text-xl font-bold text-white mb-2 group-hover:text-${{colorTheme}}-400 transition-colors">${{item.title}}</h3>
          <p class="text-gray-500 text-sm mb-4 leading-relaxed">${{item.snippet}}</p>
          <div class="flex flex-wrap gap-2 mb-4">
            ${{tagsHtml}}
          </div>
          <div class="flex items-center justify-between text-xs text-gray-600 mt-auto">
            <span>Hover to view</span>
            <span class="text-${{colorTheme}}-400 group-hover:translate-x-1 transition-transform inline-block">→</span>
          </div>
        `;
        container.appendChild(card);
      }});
    }}

    function shuffleArray(array) {{
        let arr = [...array];
        for (let i = arr.length - 1; i > 0; i--) {{
            const j = Math.floor(Math.random() * (i + 1));
            [arr[i], arr[j]] = [arr[j], arr[i]];
        }}
        return arr;
    }}

    function updateActiveTab(selectedTab) {{
      tabs.forEach(tab => {{
        if(tab.getAttribute('data-tab') === selectedTab) {{
          tab.className = 'filter-btn px-6 py-2 rounded-full font-bold transition-all bg-teal-500/20 text-teal-400 border border-teal-500/50';
        }} else {{
          tab.className = 'filter-btn px-6 py-2 rounded-full font-bold transition-all glass text-gray-400 hover:text-white border-transparent';
        }}
      }});
    }}

    tabs.forEach(tab => {{
      tab.addEventListener('click', () => {{
        const category = tab.getAttribute('data-tab');
        updateActiveTab(category);
        if (category === 'All') {{
          renderCards(shuffleArray(contentData).slice(0, 9)); // showing 9 random ones
        }} else {{
          const filtered = contentData.filter(item => item.category === category);
          renderCards(filtered);
        }}
      }});
    }});

    // Initial load: Randomize and show 9 cards
    renderCards(shuffleArray(contentData).slice(0, 9));
  </script>
</body>
"""

html = html.replace(script_tag, js_logic)

with open('webvisual/nativybernotes/index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("index.html updated successfully!")
