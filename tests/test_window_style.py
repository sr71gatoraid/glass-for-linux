# SPDX-License-Identifier: GPL-2.0-or-later
"""Exercise the native Qt style with an actual window and common controls."""
import os

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from PySide6.QtCore import QRect, Qt
from PySide6.QtGui import QImage, QPainter
from PySide6.QtWidgets import (
    QApplication, QCheckBox, QComboBox, QDialog, QDockWidget, QGraphicsScene, QGraphicsView, QLineEdit,
    QListWidget, QMainWindow, QMenu, QPushButton, QScrollBar, QStyle, QStyleFactory,
    QStyleOptionButton, QStyleOptionSlider, QStyleOptionToolBar, QTreeWidget, QVBoxLayout, QWidget,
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



class DolphinMainWindow(QMainWindow):
    pass


class DolphinView(QWidget):
    pass


class PlacesPanel(QListWidget):
    pass


class KItemListContainerViewport(QGraphicsView):
    pass


def check_panes(app, style, toolbar):
    image = QImage(180, 36, QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(Qt.GlobalColor.transparent)
    option = QStyleOptionToolBar()
    option.rect = image.rect()
    option.state = QStyle.StateFlag.State_Enabled | QStyle.StateFlag.State_Horizontal
    option.palette = app.palette()
    painter = QPainter(image)
    style.drawControl(QStyle.ControlElement.CE_ToolBar, option, painter, toolbar)
    painter.end()
    assert image.pixelColor(90, 17).alpha() >= 35
    assert image.pixelColor(90, 0).alpha() <= 3 and image.pixelColor(90, 35).alpha() <= 3

    window = DolphinMainWindow()
    dock = QDockWidget('Places', window)
    places = PlacesPanel(dock)
    dock.setWidget(places)
    window.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, dock)
    body = DolphinView(window)
    body_layout = QVBoxLayout(body)
    body_layout.setContentsMargins(0, 0, 0, 0)
    file_view = KItemListContainerViewport(QGraphicsScene(body), body)
    file_view.setFrameShape(file_view.Shape.NoFrame)
    body_layout.addWidget(file_view)
    window.setCentralWidget(body)
    window.resize(600, 360)
    window.show()
    app.processEvents()
    for view, expected in ((places, 222), (file_view, 244)):
        pane = view.viewport()
        assert not pane.autoFillBackground()
        rendered = pane.grab().toImage()
        alpha = rendered.pixelColor(rendered.width()//2, rendered.height()//3).alpha()
        assert abs(alpha - expected) <= 2, (type(view).__name__, alpha, expected)
    window.close()

def check_menu_fill(popup):
    preview = popup.grab().toImage()
    x = preview.width() - 8
    upper = preview.pixelColor(x, preview.height()//5).alpha()
    middle = preview.pixelColor(x, preview.height()//2).alpha()
    lower = preview.pixelColor(x, preview.height()*4//5).alpha()
    assert 160 <= upper < middle < lower <= 212, (upper, middle, lower)


def check_shared_surfaces(app):
    dialog = QDialog()
    dialog.resize(320, 180)
    dialog.show()
    app.processEvents()
    image = dialog.grab().toImage()
    assert 228 <= image.pixelColor(image.width()//2, image.height()-8).alpha() <= 235
    dialog.close()

    window = QMainWindow()
    tree = QTreeWidget(window)
    window.setCentralWidget(tree)
    toolbar = window.addToolBar('Selection')
    combo = QComboBox(toolbar)
    combo.addItems(['One', 'Two', 'Three'])
    toolbar.addWidget(combo)
    window.resize(480, 300)
    window.show()
    app.processEvents()
    assert not tree.viewport().autoFillBackground()

    menu = QMenu(window)
    menu.addAction('First')
    menu.addAction('Second')
    menu.show()
    app.processEvents()
    check_menu_fill(menu)
    menu.close()

    combo.showPopup()
    app.processEvents()
    popup = combo.view().window()
    assert popup.inherits('QComboBoxPrivateContainer')
    assert popup.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
    assert not combo.view().viewport().autoFillBackground()
    combo.view().clearSelection()
    app.processEvents()
    check_menu_fill(popup)
    combo.hidePopup()
    window.close()


def main():
    app = QApplication(['glass-for-linux-style-test'])
    app.setDesktopFileName('com.anthropic.Claude')
    excluded_style = QStyleFactory.create('BreezeGlass')
    assert excluded_style is not None
    app.setStyle(excluded_style)
    excluded = QMainWindow()
    excluded.show()
    app.processEvents()
    assert not excluded.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
    excluded.close()
    app.setDesktopFileName('org.kde.plasmashell')
    app.setStyle(QStyleFactory.create('BreezeGlass'))
    shell_window = QMainWindow()
    shell_window.show()
    app.processEvents()
    assert not shell_window.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
    shell_menu = QMenu(shell_window)
    shell_menu.addAction('Desktop menu')
    shell_menu.addAction('Settings')
    shell_menu.show()
    app.processEvents()
    check_menu_fill(shell_menu)
    shell_menu.close()
    shell_window.close()
    app.setDesktopFileName('org.kde.dolphin')
    style = QStyleFactory.create('BreezeGlass')
    breeze = QStyleFactory.create('Breeze')
    assert breeze is not None and style is not None, QStyleFactory.keys()
    app.setStyle(style)
    window = QMainWindow()
    window.menuBar().addMenu('File')
    toolbar = window.addToolBar('Navigation')
    toolbar.addAction('Open')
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
    check_panes(app, style, toolbar)
    check_shared_surfaces(app)
    app.setStyle(breeze)
    assert not window.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
    assert not window.testAttribute(Qt.WidgetAttribute.WA_NoSystemBackground)
    print('Qt menus, dropdowns, dialogs, shared panes, native controls, and restoration passed.')


if __name__ == '__main__':
    main()
