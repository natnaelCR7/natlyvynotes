import os
import json
import re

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
            return f.read()
    except Exception:
        return ""

def get_text_pdf(filepath):
    if not PdfReader:
        return ""
    try:
        reader = PdfReader(filepath)
        text = ""
        for page in reader.pages[:2]: # only first 2 pages needed for preview
            text += page.extract_text() + " "
        return text
    except Exception:
        return ""

def get_text_docx(filepath):
    if not docx:
        return ""
    try:
        doc = docx.Document(filepath)
        return " ".join([p.text for p in doc.paragraphs[:10]])
    except Exception:
        return ""

def extract_metadata(base_dir, folders):
    items = []
    
    # Pre-defined known cyber keywords for tags
    keywords_list = ['linux', 'networking', 'osi', 'subnet', 'ctf', 'stego', 'shell', 'bash', 'cli', 'security', 'firewall', 'packet', 'wireshark']
    
    for folder in folders:
        folder_path = os.path.join(base_dir, folder)
        if not os.path.exists(folder_path):
            continue
        
        for file in os.listdir(folder_path):
            file_path = os.path.join(folder_path, file)
            if not os.path.isfile(file_path):
                continue
                
            ext = file.lower().split('.')[-1]
            title = file.replace("-", " ").replace("_", " ").rsplit(".", 1)[0].title()
            
            text = ""
            if ext == 'md':
                text = get_text_md(file_path)
            elif ext == 'pdf':
                text = get_text_pdf(file_path)
            elif ext == 'docx':
                text = get_text_docx(file_path)
                
            # clean text to make snippet
            clean_text = re.sub(r'[^a-zA-Z0-9\s.,!?]', '', text)
            clean_text = ' '.join(clean_text.split())
            snippet = clean_text[:120] + "..." if len(clean_text) > 120 else clean_text
            if not snippet:
                snippet = "Resource document for " + title
                
            # extract tags
            tags = []
            text_lower = text.lower()
            for kw in keywords_list:
                if kw in text_lower:
                    tags.append(kw)
            if not tags:
                tags = [folder.lower()[:-1] if folder.endswith('s') else folder.lower()]
                
            # icon
            icon = "📄"
            if folder == 'Notes': icon = "📝"
            if folder == 'Labs': icon = "🔬"
            if folder == 'Assignments': icon = "📋"
            
            if ext == 'pdf': icon = "📕"
            elif ext == 'png' or ext == 'jpg': icon = "🖼️"
                
            items.append({
                "category": folder,
                "title": title,
                "snippet": snippet,
                "tags": tags[:4],
                "icon": icon,
                "url": f"../../{folder}/{file}",
                "ext": ext
            })
            
    return items

if __name__ == "__main__":
    items = extract_metadata("C:/Users/mulug/Downloads/Cyber-Defense-Lab-2026-Final", ["Notes", "Labs", "Assignments"])
    with open("extracted_data.json", "w") as f:
        json.dump(items, f, indent=2)
    print("Extracted", len(items), "items")
