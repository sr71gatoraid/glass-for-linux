# SPDX-License-Identifier: GPL-2.0-or-later
"""Render the shipped frames with KSvg and check fill and mask alignment."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
os.environ.setdefault('QT_QUICK_BACKEND', 'software')

from PySide6.QtCore import QPoint, QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlComponent
from PySide6.QtQuick import QQuickView


def check_frame(path, width, height, expected_alpha):
    view = QQuickView()
    component = QQmlComponent(view.engine())
    source = f'''
        import QtQuick
        import org.kde.ksvg as KSvg
        KSvg.FrameSvgItem {{
            width: {width}
            height: {height}
            imagePath: "{path}"
        }}
    '''
    component.setData(source.encode(), QUrl())
    widget = component.create()
    assert widget is not None, component.errors()
    view.setContent(QUrl(), component, widget)
    view.setColor('transparent')
    view.resize(width, height)
    view.show()
    QGuiApplication.processEvents()
    image = view.grabWindow()
    mask = widget.property('mask')
    assert not image.isNull()
    ratio = image.width() / width
    for y in (height//5, height//2, height*4//5):
        samples = [image.pixelColor(int(x*ratio), int(y*ratio)).alpha()
                   for x in (2, 5, width//2, width-6, width-3)]
        assert max(samples) - min(samples) <= 3, (path, y, samples)
        assert all(mask.contains(QPoint(x, y)) for x in (0, width-1)), (path, y)
    assert expected_alpha[0] <= image.pixelColor(image.width()//2, image.height()//2).alpha() <= expected_alpha[1]
    assert not mask.contains(QPoint(0,0)), path
    view.close()


def main():
    app = QGuiApplication([])
    root = Path(__file__).resolve().parents[1]
    with TemporaryDirectory(prefix='glass-for-linux-frames-') as work:
        output = Path(work)
        subprocess.run([sys.executable, root/'tool/render-themes.py', root, output], check=True)
        for variant in (Path(), Path('translucent')):
            panel = variant/'widgets/panel-background.svg'
            for theme in ('glass-for-linux', 'glass-for-linux-popups'):
                check_frame(output/theme/panel, 1904, 52, (90, 120))
            check_frame(output/'glass-for-linux-popups'/variant/'dialogs/background.svg',
                        640, 460, (160, 185))
            check_frame(output/'glass-for-linux-popups'/variant/'widgets/background.svg',
                        310, 190, (205, 230))
    print('Panel, popup, and desktop widget frame checks passed.')


if __name__ == '__main__':
    main()
