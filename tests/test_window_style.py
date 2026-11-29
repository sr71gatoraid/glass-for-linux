# SPDX-License-Identifier: GPL-2.0-or-later
"""Exercise the native Qt style with an actual window and common controls."""
import os

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, QCheckBox, QLineEdit, QMainWindow, QPushButton, QScrollBar,
    QStyle, QStyleFactory, QStyleOptionSlider, QVBoxLayout, QWidget,
)


def main():
    app = QApplication(['glass-for-linux-style-test'])
    style = QStyleFactory.create('Glass')
    assert style is not None, QStyleFactory.keys()
    app.setStyle(style)
    window = QMainWindow()
    window.menuBar().addMenu('File')
    window.addToolBar('Navigation').addAction('Open')
    central = QWidget()
    layout = QVBoxLayout(central)
    scrollbar = QScrollBar(Qt.Orientation.Horizontal)
    scrollbar.setRange(0, 100)
    scrollbar.setValue(50)
    widgets = (QPushButton('Button'), QCheckBox('Check box'), QLineEdit('Input'), scrollbar)
    for widget in widgets:
        layout.addWidget(widget)
    window.setCentralWidget(central)
    window.resize(500, 320)
    window.show()
    app.processEvents()

    preview = window.grab().toImage()
    assert 210 <= preview.pixelColor(preview.width()//2, preview.height()-3).alpha() <= 225
    for widget in widgets:
        assert widget.width() > 10 and not widget.grab().isNull(), type(widget).__name__
    option = QStyleOptionSlider()
    scrollbar.initStyleOption(option)
    thumb = style.subControlRect(QStyle.ComplexControl.CC_ScrollBar, option,
                                 QStyle.SubControl.SC_ScrollBarSlider, scrollbar)
    assert thumb.width() > 8 and scrollbar.rect().contains(thumb)
    print('Tinted window and Qt controls rendered successfully.')


if __name__ == '__main__':
    main()
