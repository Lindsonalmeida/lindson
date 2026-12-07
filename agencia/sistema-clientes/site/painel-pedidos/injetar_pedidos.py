#!/usr/bin/env python3
# Aba "Pedidos · Linha Vereador" do admin (conta Zuleide, 07/12/2026). Põe o link no menu (depois de "Dossiês enviados") e
# ../admin-pedidos.js entre <!--pedidos--> no painel/admin.html do repo privado; copia a API para functions/api/. Idempotente.
# Uso: python3 injetar_pedidos.py [/home/user/centrallindsonalmeida]
import os, re, shutil, sys
D = os.path.dirname(os.path.abspath(__file__))
LINK = '<a href="#pedidosver" data-v="pedidosver"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 5h16v14H4zM4 9h16M8 13h5M8 16h8"/></svg>Pedidos · Vereador</a>'
def injetar(out):
    shutil.copy(os.path.join(D, '..', 'functions', 'api', 'pedidos-vereador.js'), os.path.join(out, 'functions', 'api', 'pedidos-vereador.js'))
    p = os.path.join(out, 'painel', 'admin.html'); h = open(p, encoding='utf-8').read()
    if 'data-v="pedidosver"' not in h:
        a = re.search(r'<a href="#dossies" data-v="dossies">.*?</a>', h, re.S) or re.search(r'<a href="#vereadores" data-v="vereadores">.*?</a>', h, re.S)
        if not a: raise SystemExit('Link Dossiês/Vereadores não achado no menu do admin.')
        h = h[:a.end()] + LINK + h[a.end():]
    bloco = '<!--pedidos-->\n<script>\n' + open(os.path.join(D, '..', 'admin-pedidos.js'), encoding='utf-8').read().replace('</', '<\\/') + '</script>\n<!--/pedidos-->'
    if '<!--pedidos-->' in h: h = re.sub(r'<!--pedidos-->.*?<!--/pedidos-->', lambda m: bloco, h, flags=re.S)
    else: h = h.replace('</body>', bloco + '\n</body>', 1) if '</body>' in h else h.rstrip('\n') + '\n' + bloco + '\n'
    open(p, 'w', encoding='utf-8').write(h); return 'ok'
if __name__ == '__main__': print('aba Pedidos:', injetar(sys.argv[1] if len(sys.argv) > 1 else '/home/user/centrallindsonalmeida'))
