# Мигурский Иван М8О-110Б
# QPainter
# Программа для рисования фигур (Ellipse и Rectangle)
# Клавиши s и r меняют фигуры на круг и квадрат соответственно
# Удерживайте Ctrl и двигайте мышью, чтобы перемещать фигуру

from PyQt5 import QtWidgets, QtGui, QtCore
import sys

# Пользовательский виджет, который позволяет рисовать фигуры
class RedFacedLabel(QtWidgets.QLabel):
    def __init__(self):
        super().__init__()

        self.m_ptPosition = None
        self.painter = QtGui.QPainter()

        # Буфер для рисования
        self.pic = QtGui.QPicture()
        self.painter.begin(self.pic)  # Работа с буфером
        self.painter.save()
        self.setMouseTracking(True)  # Включить отслеживание мыши без нажатия кнопки

        self.graph_objects = []  # Список фигур: (x, y, f), где f - 's' или 'r'
        self.clicked_coordinates = None
        self.figure = 's'  # Текущая фигура: 's' – круг, 'r' – квадрат

        self.is_new_figure = False  # Флаг новой фигуры
        self.is_move_figure = False  # Флаг перемещения фигуры

        # Настройки пера
        self.painter.setBrush(QtGui.QBrush(QtCore.Qt.white))
        self.painter.setPen(QtGui.QPen(QtCore.Qt.black))
        self.painter.restore()
        self.painter.end()

    # Обработка движения мыши
    def mouseMoveEvent(self, event):
        objects = []
        first = True
        for x, y, f in self.graph_objects:
            # Проверка, находится ли мышь в области фигуры и активен режим перемещения
            if event.x() - 30 <= x <= event.x() + 30 and event.y() - 30 <= y <= event.y() + 30 and self.is_move_figure:
                objects.append((event.x(), event.y(), f))
                self.is_new_figure = True
                break
        # Обновление позиций фигур
        for x, y, f in self.graph_objects:
            if event.x() - 30 <= x <= event.x() + 30 and event.y() - 30 <= y <= event.y() + 30 and self.is_move_figure and first:
                first = False
                continue
            else:
                objects.append((x, y, f))
        self.graph_objects = objects
        self.redraw_all_picture()
        self.repaint()

    # Обработка нажатия клавиш
    def keyPressEvent(self, event):
        if event.key() == QtCore.Qt.Key_Control:
            self.is_move_figure = True
        if event.key() == QtCore.Qt.Key_R:
            self.figure = 'r'  # Переключение на квадрат
        if event.key() == QtCore.Qt.Key_S:
            self.figure = 's'  # Переключение на круг
        event.accept()

    # Обработка отпускания клавиш
    def keyReleaseEvent(self, event):
        if event.key() == QtCore.Qt.Key_Control:
            self.is_move_figure = False

    # Обработка клика мыши
    def mousePressEvent(self, mev):
        if self.is_move_figure:
            return
        point_coords = mev.pos()
        # Добавляем новую фигуру в список
        self.graph_objects.append((point_coords.x(), point_coords.y(), self.figure))
        self.is_new_figure = True
        self.repaint()

    # Основная отрисовка
    def paintEvent(self, ev):
        super().paintEvent(ev)
        if self.is_new_figure:
            # Создаем буфер для рисования новой фигуры
            picture_buffer = QtGui.QPicture()
            self.painter.begin(picture_buffer)
            self.painter.drawPicture(0, 0, self.pic)
            self.painter.setBrush(QtGui.QBrush(QtCore.Qt.red))
            x, y, f = self.graph_objects[-1]
            # Рисуем фигуру в зависимости от типа
            if f == 's':
                self.painter.drawEllipse(x - 30, y - 30, 60, 60)
            if f == 'r':
                self.painter.drawRect(x - 30, y - 30, 60, 60)
            self.painter.save()
            self.painter.end()
            self.is_new_figure = False
            self.pic = picture_buffer

        # Отрисовка всего буфера
        self.painter.begin(self)
        self.painter.drawPicture(0, 0, self.pic)
        self.painter.end()

    # Перерисовка всех фигур
    def redraw_all_picture(self):
        self.painter.begin(self.pic)
        self.painter.setBrush(QtGui.QBrush(QtCore.Qt.red))
        for x, y, f in self.graph_objects:
            if f == 's':
                self.painter.drawEllipse(x - 30, y - 30, 60, 60)
            if f == 'r':
                self.painter.drawRect(x - 30, y - 30, 60, 60)
        self.painter.end()
        self.repaint()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    label = RedFacedLabel()
    label.showMaximized()
    sys.exit(app.exec_())
