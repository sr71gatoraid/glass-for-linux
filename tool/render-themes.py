# SPDX-License-Identifier: GPL-2.0-or-later
"""Build Plasma themes from the shipped profile and frame artwork."""
import json
from pathlib import Path
import shutil
import sys
import xml.etree.ElementTree as ET

SVG = '{http://www.w3.org/2000/svg}'
for prefix, uri in [
    ('', SVG[1:-1]), ('xlink', 'http://www.w3.org/1999/xlink'),
    ('inkscape', 'http://www.inkscape.org/namespaces/inkscape'),
    ('sodipodi', 'http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd'),
]:
    ET.register_namespace(prefix, uri)


def frame(source, target, tint, popup=False):
    art = ET.parse(source)
    nodes = {el.get('id'): el for el in art.iter() if el.get('id')}
    stops = nodes['panel-glass-sheen'].findall(SVG + 'stop')
    for stop, alpha in zip(stops, tint, strict=True):
        stop.set('stop-opacity', str(alpha))
    if popup:
        for edge, size, origin in [('top', 'height', 'y'), ('bottom', 'height', 'y'),
                                   ('left', 'width', 'x'), ('right', 'width', 'x')]:
            margin = nodes[f'hint-{edge}-margin']
            margin.set(size, '8')
            if edge in {'right', 'bottom'}:
                margin.set(origin, str(float(margin.get(origin)) - 4))
    target.parent.mkdir(parents=True, exist_ok=True)
    art.write(target, encoding='utf-8', xml_declaration=True)


def main(source, destination):
    profile = json.loads((source/'profiles/default.json').read_text())
    for suffix, name in [('', 'Piss Caca glass bl edition'), ('-popups', 'Piss Caca glass bl edition with Popups')]:
        theme = destination/f'glass-for-linux{suffix}'
        theme.mkdir(parents=True, exist_ok=True)
        metadata = {'KPlugin': {'Id': theme.name, 'Name': name, 'Version': '0.2.0',
                               'Description': 'Live glass surfaces for Plasma', 'License': 'LGPL'},
                    'X-Plasma-API': '6.0'}
        (theme/'metadata.json').write_text(json.dumps(metadata, indent=2)+'\n')
        shutil.copyfile(source/'theme/plasmarc', theme/'plasmarc')
        for variant in [Path(), Path('translucent')]:
            panel = variant/'widgets/panel-background.svg'
            frame(source/'theme'/panel, theme/panel, profile['surfaces']['panel']['tintAlpha'])
            if suffix:
                frame(source/'theme'/panel, theme/variant/'dialogs/background.svg',
                      profile['surfaces']['appletPopups']['tintAlpha'], popup=True)
                frame(source/'theme'/panel, theme/variant/'widgets/background.svg',
                      profile['surfaces']['desktopWidgets']['tintAlpha'], popup=True)


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))
