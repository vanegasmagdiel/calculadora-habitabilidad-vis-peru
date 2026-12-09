#!/usr/bin/env python3
"""Comprueba el sitio compilado en archivo local, en HTTP y en vista móvil."""
from argparse import ArgumentParser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import expect, sync_playwright

parser = ArgumentParser(description=__doc__)
parser.add_argument('--browser', help='Ruta a Chromium, si no se usa el de Playwright')
args = parser.parse_args()
site = Path(__file__).resolve().parents[1] / 'dist'
assert (site / 'index.html').exists(), 'Primero genera dist con --check --pages'


class LocalHandler(SimpleHTTPRequestHandler):
    def log_message(self, fmt, *items):
        pass


with ThreadingHTTPServer(('127.0.0.1', 0), partial(LocalHandler, directory=site.parent)) as server:
    Thread(target=server.serve_forever, daemon=True).start()
    with sync_playwright() as playwright:
        options = {'executable_path': args.browser} if args.browser else {}
        browser = playwright.chromium.launch(**options)
        try:
            page = browser.new_page(viewport={'width': 1280, 'height': 1000})
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            subpath = f'http://127.0.0.1:{server.server_port}/{site.name}/'
            for url in [(site/'index.html').as_uri(), subpath]:
                page.goto(url, wait_until='load')
                expect(page.get_by_role('heading',name='Escenarios de habitabilidad')).to_be_visible()
                expect(page.locator('#resumen')).to_contain_text('97,0')
                expect(page.locator('#escenario option')).to_have_count(5)
                expect(page.locator('#dimensiones tr')).to_have_count(6)
                expect(page.locator('#metricas tr')).to_have_count(22)
                expect(page.locator('#identificadores')).to_contain_text('Pendiente')
                page.locator('#escenario').select_option('A-movilidad')
                expect(page.locator('#resumen')).to_contain_text('32,8')
                expect(page.locator('#resumen')).to_contain_text('67,0 → 67,0')
                page.locator('#escenario').select_option('A-parque')
                page.locator('#indicador').select_option('parquePorUsuario')
                expect(page.locator('#grafico')).to_have_attribute('aria-label',
                    'Parque público operativo: base A 2,4 y escenario 6,0 m²/usuario.')
                with page.expect_download() as downloaded:
                    page.get_by_role('link', name='Resultados CSV').click()
                assert downloaded.value.suggested_filename == 'resultados.csv'
                with page.expect_download() as downloaded:
                    page.get_by_role('link', name='Descargar las 64 corridas de sensibilidad').click()
                expect(page.get_by_text('Son 63 vectores de pesos distintos', exact=False)).to_be_visible()
                assert downloaded.value.suggested_filename == 'sensibilidad_emparejada.csv'
                assert downloaded.value.path().read_bytes() == (site/'sensibilidad_emparejada.csv').read_bytes()
                page.get_by_role('link',name='Abrir la calculadora').click()
                page.wait_for_load_state('load')
                expect(page.locator('#example-a')).to_be_visible()
                expect(page.locator('#example-b')).to_be_visible()
            page.set_viewport_size({'width': 360,'height': 800})
            page.goto(f'{subpath}?escenario=A-agua&indicador=horasAgua')
            expect(page.locator('#grafico')).to_have_attribute('aria-label',
                'Disponibilidad diaria de agua: base A 16 y escenario 24 h/día.')
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            assert not errors, errors
        finally:
            browser.close()
            server.shutdown()
print('Visor comprobado desde archivo local y HTTP bajo subruta, con descargas, enlaces y ancho móvil.')
