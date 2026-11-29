# SPDX-License-Identifier: GPL-2.0-or-later
"""Exercise the native Qt style with an actual window and common controls."""
import os

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from PySide6.QtCore import QRect, Qt
from PySide6.QtGui import QImage, QPainter
from PySide6.QtWidgets import (
    QApplication, QCheckBox, QLineEdit, QMainWindow, QPushButton, QScrollBar,
    QStyle, QStyleFactory, QStyleOptionButton, QStyleOptionSlider, QVBoxLayout, QWidget,
)


def render_button(style, palette):
    image = QImage(100, 32, QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(Qt.GlobalColor.transparent)
    option = QStyleOptionButton()
    option.rect = QRect(0, 0, 100, 32)
    option.state = QStyle.StateFlag.State_Enabled | QStyle.StateFlag.State_Active
    option.palette = palette
    option.text = 'Open'
    painter = QPainter(image)
    style.drawControl(QStyle.ControlElement.CE_PushButton, option, painter)
    painter.end()
    return image


def main():
    app = QApplication(['glass-for-linux-style-test'])
    style = QStyleFactory.create('BreezeGlass')
    breeze = QStyleFactory.create('Breeze')
    assert breeze is not None and style is not None, QStyleFactory.keys()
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
    left, right = 2, preview.width()-3
    alphas = []
    for y in (1, 22, 45, 65, 100):
        a = preview.pixelColor(left, y).alpha()
        b = preview.pixelColor(right, y).alpha()
        assert abs(a-b) <= 1, (y, a, b)
        alphas.append(a)
    assert 212 <= alphas[0] <= 218 and alphas[-1] == 232, alphas
    assert alphas == sorted(alphas), alphas
    assert render_button(style, app.palette()) == render_button(breeze, app.palette())
    for widget in widgets:
        assert widget.width() > 10 and not widget.grab().isNull(), type(widget).__name__
    option = QStyleOptionSlider()
    scrollbar.initStyleOption(option)
    thumb = style.subControlRect(QStyle.ComplexControl.CC_ScrollBar, option,
                                 QStyle.SubControl.SC_ScrollBarSlider, scrollbar)
    native_thumb = breeze.subControlRect(QStyle.ComplexControl.CC_ScrollBar, option,
                                         QStyle.SubControl.SC_ScrollBarSlider, scrollbar)
    assert thumb == native_thumb and scrollbar.rect().contains(thumb)
    app.setStyle(breeze)
    assert not window.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
    assert not window.testAttribute(Qt.WidgetAttribute.WA_NoSystemBackground)
    print('Continuous backdrop, native controls, and style restoration passed.')


if __name__ == '__main__':
    main()
