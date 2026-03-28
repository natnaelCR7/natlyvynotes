import os
import json
import re

try:
    import markdown
except ImportError:
    markdown = None

try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None

try:
    import docx
except ImportError:
    docx = None

def get_text_md(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            if markdown:
                return markdown.markdown(content, extensions=['fenced_code', 'tables'])
            else:
                return f"<pre class='mac-terminal'><code>{content}</code></pre>"
    except Exception as e:
        return f"<p>Error reading MD: {e}</p>"

def get_text_pdf(filepath):
    if not PdfReader:
        return "<p>PyPDF not installed</p>"
    try:
        reader = PdfReader(filepath)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n\n"
        return f"<pre class='mac-terminal'><code>{text}</code></pre>"
    except Exception as e:
        return f"<p>Error reading PDF: {e}</p>"

def get_text_docx(filepath):
    if not docx:
        return "<p>python-docx not installed</p>"
    try:
        doc = docx.Document(filepath)
        text = "\n\n".join([p.text for p in doc.paragraphs if p.text.strip()])
        return f"<pre class='mac-terminal'><code>{text}</code></pre>"
    except Exception as e:
        return f"<p>Error reading DOCX: {e}</p>"


TEMPLATE = """<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — NatIvyberNotes</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;900&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet" />
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          fontFamily: {{ sans: ['Inter','sans-serif'], mono: ['JetBrains Mono','monospace'] }},
        }}
      }}
    }}
  </script>
  <style>
    body {{ background-color: #030712; font-family: 'Inter', sans-serif; }}
    .grid-bg {{ background-image: linear-gradient(rgba(20,184,166,0.04) 1px, transparent 1px), linear-gradient(90deg, rgba(20,184,166,0.04) 1px, transparent 1px); background-size: 40px 40px; }}
    .glass {{ background: rgba(255,255,255,0.03); backdrop-filter: blur(12px); border: 1px solid rgba(20,184,166,0.12); }}
    .glass-card {{ background: linear-gradient(135deg, rgba(13,21,38,0.95) 0%, rgba(10,15,30,0.98) 100%); border: 1px solid rgba(20,184,166,0.15); }}
    
    /* Document typography */
    .doc-content h1 {{ font-size: 2.5rem; font-weight: 900; color: #fff; margin-bottom: 1.5rem; }}
    .doc-content h2 {{ font-size: 1.8rem; font-weight: 700; color: #2dd4bf; margin-top: 2rem; margin-bottom: 1rem; border-bottom: 1px solid rgba(45,212,191,0.2); padding-bottom: 0.5rem; }}
    .doc-content h3 {{ font-size: 1.4rem; font-weight: 600; color: #fff; margin-top: 1.5rem; margin-bottom: 0.75rem; }}
    .doc-content p {{ color: #9ca3af; line-height: 1.7; margin-bottom: 1.25rem; }}
    .doc-content ul {{ list-style-type: disc; padding-left: 1.5rem; color: #9ca3af; margin-bottom: 1.25rem; }}
    .doc-content ol {{ list-style-type: decimal; padding-left: 1.5rem; color: #9ca3af; margin-bottom: 1.25rem; }}
    .doc-content li {{ margin-bottom: 0.5rem; }}
    
    /* Macbook Terminal Styling for all pre/code blocks */
    .doc-content pre, .mac-terminal {{ 
        background: #05100a; 
        border: 1px solid #14b8a6; 
        border-radius: 10px; 
        font-family: 'JetBrains Mono', monospace; 
        overflow: hidden; 
        margin: 2rem 0;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    }}
    .doc-content pre::before, .mac-terminal::before {{ 
        content: '🔴 🟡 🟢   Terminal Viewer'; 
        display: block; 
        background: #0a1a10; 
        border-bottom: 1px solid #14b8a633; 
        padding: 10px 16px; 
        font-size: 12px; 
        color: #6b7280; 
        letter-spacing: 3px; 
        font-family: 'Inter', sans-serif;
    }}
    .doc-content pre code, .mac-terminal code {{ 
        display: block; 
        padding: 20px; 
        color: #2dd4bf; 
        font-size: 0.9em;
        white-space: pre-wrap;
        word-wrap: break-word;
    }}
    .doc-content code {{
        background: rgba(20,184,166,0.12); color: #2dd4bf; padding: 2px 6px; border-radius: 4px; font-family: 'JetBrains Mono', monospace; font-size: 0.875em;
    }}
    
  </style>
</head>
<body class="min-h-screen text-gray-100">

  <!-- Navbar -->
  <nav class="fixed top-0 w-full z-50 glass border-b border-teal-500/10">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
      <a href="index.html" class="flex items-center gap-3 hover:opacity-80 transition-opacity">
        <div class="w-7 h-7 rounded-lg bg-gradient-to-br from-teal-400 to-cyan-600 flex items-center justify-center shadow-lg shadow-teal-500/30">
          <span class="text-black font-black text-xs font-mono">N</span>
        </div>
        <span class="font-bold text-sm tracking-tight"><span class="text-teal-400">Nat</span><span class="text-white">IvyberNotes</span></span>
      </a>
      <div class="flex items-center gap-3 text-sm">
        <a href="index.html" class="px-4 py-2 rounded-lg glass border border-teal-500/20 text-teal-400 hover:border-teal-400/40 transition-all font-medium">← Back to Dashboard</a>
      </div>
    </div>
  </nav>

  <div class="grid-bg min-h-screen pt-16">
    <!-- Hero -->
    <div class="relative py-16 px-4 text-center overflow-hidden border-b border-gray-800/50">
      <div class="absolute inset-0 bg-gradient-to-b from-teal-900/10 to-transparent pointer-events-none"></div>
      <div class="relative max-w-4xl mx-auto">
        <span class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-mono mb-6 bg-teal-500/10 text-teal-400 border border-teal-500/30 uppercase tracking-widest">{category}</span>
        <div class="text-6xl mb-6 drop-shadow-2xl">{icon}</div>
        <h1 class="text-4xl sm:text-5xl lg:text-6xl font-black text-white mb-6 tracking-tight">{title}</h1>
        <p class="text-gray-400 text-lg max-w-2xl mx-auto leading-relaxed">{snippet}</p>
      </div>
    </div>

    <div class="max-w-5xl mx-auto px-4 py-16">
      <div class="glass-card rounded-3xl p-8 sm:p-12 doc-content shadow-2xl">
        {content}
      </div>
    </div>
  </div>

</body>
</html>
"""

def generate_pages():
    with open('extracted_data.json', 'r', encoding='utf-8') as f:
        items = json.load(f)

    # Base directory for the source files
    source_dir = 'C:/Users/mulug/Downloads/Cyber-Defense-Lab-2026-Final'
    output_dir = os.path.join(source_dir, 'webvisual', 'nativybernotes')

    for item in items:
        # Determine original full file path
        # Example url: "../../Notes/Module-1-Linux-Fundamentals.md"
        # Since the item originally expects relative path from nativybernotes, mapping to absolute:
        filename = item['url'].split('/')[-1]
        folder = item['category']
        filepath = os.path.join(source_dir, folder, filename)

        # Generate a slugified filename for HTML
        safe_title = re.sub(r'[^a-z0-9]', '_', item['title'].lower().strip())
        safe_title = re.sub(r'_+', '_', safe_title).strip('_')
        out_filename = f"doc_{safe_title}.html"
        out_filepath = os.path.join(output_dir, out_filename)

        ext = item['ext']
        if ext == 'md':
            content = get_text_md(filepath)
        elif ext == 'pdf':
            content = get_text_pdf(filepath)
        elif ext == 'docx':
            content = get_text_docx(filepath)
        elif ext == 'png' or ext == 'jpg':
            content = f"<div class='mac-terminal'><code><p>Image File: {filename} Cannot be parsed into text. View original asset if needed.</p></code></div>"
        else:
            content = f"<div class='mac-terminal'><code><p>Unknown file format: {ext}</p></code></div>"

        html = TEMPLATE.format(
            title=item['title'],
            category=item['category'],
            icon=item['icon'],
            snippet=item['snippet'],
            content=content
        )

        with open(out_filepath, 'w', encoding='utf-8') as f:
            f.write(html)
            
        print(f"Generated {out_filename}")
        
        # Update URL
        item['url'] = out_filename

    # Save mutated extracted_data.json
    with open('extracted_data.json', 'w', encoding='utf-8') as f:
        json.dump(items, f, indent=2)

if __name__ == "__main__":
    generate_pages()
