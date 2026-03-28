import os
import re

THEME_CSS = """
<!-- Global Theme CSS -->
<style>
body.light-theme {
    background-color: #f8fafc !important;
    color: #0f172a !important;
}
.light-theme .bg-gray-950, .light-theme .bg-gray-900\\/50, .light-theme .bg-black\\/40, .light-theme .glass-card, .light-theme .glass, .light-theme .quiz-option {
    background: #ffffff !important;
    background-color: #ffffff !important;
    border-color: #e2e8f0 !important;
}
.light-theme .text-white { color: #0f172a !important; }
.light-theme .text-gray-400, .light-theme .text-gray-500, .light-theme .text-gray-300 { color: #475569 !important; }
.light-theme .terminal-block, .light-theme .doc-content pre { background: #f1f5f9 !important; border-color: #cbd5e1 !important; box-shadow: none !important; }
.light-theme .terminal-bar, .light-theme .doc-content pre::before { background: #e2e8f0 !important; border-bottom: 1px solid #cbd5e1 !important; }
.light-theme code.inline, .light-theme .highlight-box { background: rgba(20,184,166,0.1) !important; color: #0d9488 !important; }
.light-theme .grid-bg { background-image: linear-gradient(rgba(20,184,166,0.15) 1px, transparent 1px), linear-gradient(90deg, rgba(20,184,166,0.15) 1px, transparent 1px) !important; }
.light-theme .doc-content h1, .light-theme .doc-content h3, .light-theme h2 { color: #0f172a !important; }
.light-theme .doc-content p, .light-theme .doc-content ul, .light-theme .doc-content li { color: #334155 !important; }
</style>
</head>
"""

THEME_JS = """
<!-- Global Theme Logic -->
<script>
  function toggleTheme() {
    document.body.classList.toggle('light-theme');
    const isLight = document.body.classList.contains('light-theme');
    localStorage.setItem('theme', isLight ? 'light' : 'dark');
    const icon = document.getElementById('theme-icon');
    if (icon) icon.textContent = isLight ? '🌙' : '☀️';
  }
  // Immediately apply theme before DOM full load to prevent flash
  if (localStorage.getItem('theme') === 'light') {
    document.body.classList.add('light-theme');
  }
  document.addEventListener('DOMContentLoaded', () => {
    if (localStorage.getItem('theme') === 'light') {
       const icon = document.getElementById('theme-icon');
       if (icon) icon.textContent = '🌙';
    }
  });
</script>
</body>
"""

TOGGLE_BTN = """<button onclick="toggleTheme()" class="w-8 h-8 rounded-full flex items-center justify-center bg-gray-800 text-white hover:bg-gray-700 transition-colors border border-gray-700 shadow-lg ml-2" title="Toggle Light/Dark Mode"><span id="theme-icon" class="text-sm">☀️</span></button>"""

def process_html_file(filepath, depth_to_root):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Update IP tool tracker link
        if depth_to_root == 0:
            content = re.sub(r'href="\.\./iptool/index\.html"', 'href="iptool_tracker.html"', content)
            content = re.sub(r'href="iptool\.html"', 'href="iptool_tracker.html"', content)
        elif depth_to_root == 1:
            content = re.sub(r'href="\.\./iptool/index\.html"', 'href="../iptool_tracker.html"', content)
            content = re.sub(r'href="iptool\.html"', 'href="../iptool_tracker.html"', content)
        elif depth_to_root == 2:
            content = re.sub(r'href="\.\./\.\./iptool/index\.html"', 'href="../../iptool_tracker.html"', content)
        
        # Inject CSS
        if '</head>' in content and 'Global Theme CSS' not in content:
            content = content.replace('</head>', THEME_CSS, 1)
            
        # Inject JS
        if '</body>' in content and 'toggleTheme()' not in content:
            content = content.replace('</body>', THEME_JS, 1)
            
        # Inject Button into Nav
        # Finding the last closing div of the nav controls
        # Usually looks like </div></div></nav> or similar.
        # An easier way: find the nav block ending, inject before it finishes computing flex
        if 'class="fixed top-0' in content or '<nav' in content:
            if 'toggleTheme()' not in content.split('</nav>')[0]:
                # Locate right-side items container
                # For module pages: <div class="flex items-center gap-3 text-sm">
                # For index.html: <div class="hidden md:flex items-center gap-6 text-sm text-gray-400">
                # And the mobile button container: <div class="md:hidden">
                # Best way is to just do a smart regex replacement
                # We'll just append it to the wrapper that contains the NativyberNotes brand
                content = re.sub(
                    r'(<div[^>]*class="[^"]*flex items-center[^"]*"(?:(?!<div).)*?)>(\s*<a[^>]*>.*?</a>\s*)</div>',
                    r'\1>\2 ' + TOGGLE_BTN + r' </div>',
                    content,
                    count=1
                )
                
                # If regex fails, fallback: inject right before </nav> inside the main flex box
                if TOGGLE_BTN not in content:
                    content = re.sub(r'(</nav>)', f'<div class="fixed top-3 right-4 z-[99]">{TOGGLE_BTN}</div>\\1', content, count=1)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Processed: {os.path.basename(filepath)}")
    except Exception as e:
        print(f"Failed processing {filepath}: {e}")

def main():
    base_dir = "C:/Users/mulug/Downloads/Cyber-Defense-Lab-2026-Final"
    
    # Process root
    root_file = os.path.join(base_dir, "iptool_tracker.html")
    if os.path.exists(root_file):
        process_html_file(root_file, 0)
        
    # Process nativybernotes/
    nav_dir = os.path.join(base_dir, "webvisual", "nativybernotes")
    if os.path.exists(nav_dir):
        for f in os.listdir(nav_dir):
            if f.endswith(".html"):
                process_html_file(os.path.join(nav_dir, f), 1)
                
if __name__ == "__main__":
    main()
