#!/usr/bin/env python3
"""
Script pour extraire le CSS et JavaScript des fichiers HTML
et les placer dans des fichiers séparés
"""

import re
import os
from pathlib import Path

def extract_css_js(html_file, output_dir):
    """Extrait le CSS et JS d'un fichier HTML"""
    
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    filename = Path(html_file).stem
    
    # Extraire le CSS
    css_pattern = r'<style>(.*?)</style>'
    css_matches = re.findall(css_pattern, content, re.DOTALL)
    
    if css_matches:
        css_content = '\n\n'.join(css_matches)
        css_file = os.path.join(output_dir, 'css', f'{filename}.css')
        with open(css_file, 'w', encoding='utf-8') as f:
            f.write(css_content)
        print(f"✓ CSS extrait: {filename}.css")
    
    # Extraire le JavaScript
    js_pattern = r'<script>(.*?)</script>'
    js_matches = re.findall(js_pattern, content, re.DOTALL)
    
    if js_matches:
        js_content = '\n\n'.join(js_matches)
        js_file = os.path.join(output_dir, 'js', f'{filename}.js')
        with open(js_file, 'w', encoding='utf-8') as f:
            f.write(js_content)
        print(f"✓ JavaScript extrait: {filename}.js")
    
    # Créer une version HTML modifiée avec liens externes
    modified_content = content
    
    # Remplacer les balises <style> par un link
    modified_content = re.sub(
        r'<style>.*?</style>',
        f'<link rel="stylesheet" href="css/{filename}.css"/>',
        modified_content,
        flags=re.DOTALL
    )
    
    # Remplacer les balises <script> par un script externe
    modified_content = re.sub(
        r'<script>(.*?)</script>',
        f'<script src="js/{filename}.js"></script>',
        modified_content,
        flags=re.DOTALL
    )
    
    # Sauvegarder le HTML modifié
    modified_file = os.path.join(output_dir, f'{filename}.html')
    with open(modified_file, 'w', encoding='utf-8') as f:
        f.write(modified_content)
    print(f"✓ HTML modifié: {filename}.html\n")

def main():
    base_dir = '/home/claude/carlos-shop'
    html_files = [
        'index.html',
        'shop.html',
        'checkout.html',
        'connexion.html',
        'inscription.html',
        'admin.html',
        'suivi_commandes.html'
    ]
    
    # Créer les dossiers si nécessaire
    os.makedirs(os.path.join(base_dir, 'css'), exist_ok=True)
    os.makedirs(os.path.join(base_dir, 'js'), exist_ok=True)
    
    print("🔄 Extraction du CSS et JavaScript...\n")
    
    for html_file in html_files:
        filepath = os.path.join(base_dir, html_file)
        if os.path.exists(filepath):
            extract_css_js(filepath, base_dir)
    
    print("✅ Extraction terminée!")
    print(f"\n📁 Structure créée:")
    print(f"   {base_dir}/css/")
    print(f"   {base_dir}/js/")
    print(f"   {base_dir}/*.html (modifiés)")

if __name__ == '__main__':
    main()
