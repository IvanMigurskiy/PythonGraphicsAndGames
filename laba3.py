# Мигурский Иван М8О-110Б
# Змейка (Snake Game)

import numpy as np
from pyqtgraph.Qt import QtGui, QtCore, QtWidgets
import pyqtgraph as pg
import sys
import random

# Class representing the snake
class Snake(QtWidgets.QWidget):
    def __init__(self, parent, _vb):
        super().__init__(parent=parent)
        self.vb = _vb  # ViewBox for drawing
        self.body = []  # List to hold snake segments (rectangles)
        self.grow = False  # Flag to indicate if snake should grow
        # Initialize snake coordinates (list of [x, y])
        self.coords = [[0, 0], [1, 0], [2, 0], [3, 0], [4, 0]]

        # Create initial snake segments
        for i in range(5):
            rectangle = QtGui.QGraphicsRectItem(QtCore.QRectF(0, 0, 1, 1))
            rectangle.setPen(pg.mkPen(25, 0, 0))
            rectangle.setBrush(pg.mkBrush(255, 0, 0))
            self.body.append(rectangle)
            self.vb.addItem(rectangle)

        self.draw()
        self.direction = None  # Current direction of movement

    # Draw the snake segments at their current positions
    def draw(self):
        for rect, crd in zip(self.body, self.coords):
            rect.setPos(QtCore.QPointF(crd[0], crd[1]))

    # Get position of the snake's head
    def head_pos(self):
        return self.body[-1].pos()

    # Check if the snake has collided with itself
    def intersection(self):
        if self.coords[-1] in self.coords[:-1]:
            return True
        return False

    # Handle key press events to change direction
    def keyPressEvent(self, ev):
        if ev.key() == QtCore.Qt.Key_Right:
            self.direction = "right"
            ev.accept()
            return
        elif ev.key() == QtCore.Qt.Key_Left:
            self.direction = "left"
            ev.accept()
            return
        elif ev.key() == QtCore.Qt.Key_Down:
            self.direction = "down"
            ev.accept()
            return
        elif ev.key() == QtCore.Qt.Key_Up:
            self.direction = "up"
            ev.accept()
            return
        elif ev.key() == QtCore.Qt.Key_Space:
            ev.ignore()
            return
        ev.ignore()

    # Move the snake in the current direction
    def move(self):
        if self.direction is None:
            return

        # Move the head segment based on direction
        if self.direction == "right":
            self.body[-1].moveBy(1, 0)
        elif self.direction == "up":
            self.body[-1].moveBy(0, 1)
        elif self.direction == "down":
            self.body[-1].moveBy(0, -1)
        elif self.direction == "left":
            self.body[-1].moveBy(-1, 0)

        # Append new head position to coords
        self.coords.append([self.body[-1].pos().x(), self.body[-1].pos().y()])

        # If snake is not growing, remove tail segment
        if self.grow:
            rectangle = QtGui.QGraphicsRectItem(QtCore.QRectF(0, 0, 1, 1))
            rectangle.setPen(pg.mkPen(25, 0, 0))
            rectangle.setBrush(pg.mkBrush(255, 0, 0))
            self.body.append(rectangle)
            self.vb.addItem(rectangle)
            self.grow = False
        else:
            self.coords = self.coords[1:]

        self.draw()

# Main game window class
class Game(QtGui.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('pyqtgraph example: flying brick')
        self.show()
        self.resize(800, 600)

        # Create plot widget and set as central widget
        self.gw = pg.PlotWidget()
        self.setCentralWidget(self.gw)
        self.vb = self.gw.getPlotItem().getViewBox()

        # Timer for game updates
        self.t = QtCore.QTimer()
        self.t.timeout.connect(self.update)
        self.t.start(50)

        # Draw the game field (background rectangle)
        self.field = QtGui.QGraphicsRectItem(QtCore.QRectF(-50, -50, 100, 100))
        self.field.setPen(pg.mkPen(255, 0, 0))
        self.field.setBrush(pg.mkBrush(27, 102, 34))
        self.vb.addItem(self.field)

        # Instantiate the snake
        self.snake = Snake(parent=self, _vb=self.vb)
        self.snake.grabKeyboard()

        # Initialize points and create food item
        self.points = 0
        self.food = QtGui.QGraphicsRectItem(QtCore.QRectF(0, 0, 1, 1))
        self.food.setPos(QtCore.QPointF(random.randint(-49, 49), random.randint(-49, 49)))
        self.food.setPen(pg.mkPen(255, 255, 0))
        self.food.setBrush(pg.mkBrush(255, 255, 0))
        self.vb.addItem(self.food)

    # Update game state
    def update(self):
        try:
            position = self.snake.head_pos()
        except IndexError:
            # If snake is empty, place a dummy position far away
            ood = QtGui.QGraphicsRectItem(QtCore.QRectF(0, 0, 1, 1))
            ood.setPos(QtCore.QPointF(101, 101))
            position = ood.pos()

        # Check if snake's head is on the food
        if position.x() == self.food.pos().x() and position.y() == self.food.pos().y():
            self.snake.grow = True
            # Move food to new random position
            self.food.setPos(QtCore.QPointF(random.randint(-49, 49), random.randint(-49, 49)))
            self.points += 1
            print("points = " + str(self.points))
        # Move snake if within boundaries
        if position.x() < 100:
            self.snake.move()

        # Check for game over conditions
        if not (50 > position.x() > -50 and 50 > position.y() > -50) or self.snake.intersection():
            print("Game over...")
            # Reset snake
            self.snake.coords = [[0, 0], [1, 0], [2, 0], [3, 0], [4, 0]]
            for body in self.snake.body:
                self.vb.removeItem(body)
            self.snake.body = []
            # Re-initialize snake segments
            for i in range(5):
                rectangle = QtGui.QGraphicsRectItem(QtCore.QRectF(0, 0, 1, 1))
                rectangle.setPen(pg.mkPen(25, 0, 0))
                rectangle.setBrush(pg.mkBrush(255, 0, 0))
                self.snake.body.append(rectangle)
                self.vb.addItem(rectangle)
            self.snake.direction = None
            self.snake.draw()

    # Handle key press events to toggle game pause
    def keyPressEvent(self, ev):
        if ev.key() == QtCore.Qt.Key_Space:
            if self.t.isActive():
                self.t.stop()
            else:
                self.t.start(50)
            ev.accept()
            return
        ev.ignore()

# Main entry point
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    game = Game()
    sys.exit(app.exec_())
