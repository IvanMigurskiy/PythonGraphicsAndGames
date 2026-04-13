# Мигурский Иван М8О-110Б
# Домик хобита (Hobbit House)

from pyqtgraph.Qt import QtGui, QtCore
import pyqtgraph as pg
import sys

# Function to validate that a value is a non-negative int or float
def valid_value(x):
    if type(x).__name__ == "int" or type(x).__name__ == "float":
        if x < 0:
            print("NEGATIVE value")
            exit(-1)
        return
    print("ERROR TYPE")
    exit(-1)

# Function to validate that a position is an int or float
def valid_position(x):
    if type(x).__name__ == "int" or type(x).__name__ == "float":
        return
    print("ERROR TYPE")
    exit(-1)

# Class representing a square shape
class MySquare:
    def __init__(self, x, y, w, h):
        # Initialize position and size
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        # Create rectangle graphics item
        self.body = QtGui.QGraphicsRectItem(QtCore.QRectF(self.x, self.y, self.w, self.h))
        # Default color (white)
        self.color = (255, 255, 255)

    # Draw the square on the given graphics box
    def draw(self, verbBox):
        self.body.setBrush(pg.mkBrush(self.color))
        self.body.setPen(pg.mkPen("000000"))
        verbBox.addItem(self.body)

    # Set new position
    def set_pos(self, x, y):
        valid_position(x)
        valid_position(y)
        self.x = x
        self.y = y
        # Re-create the graphics item with new position
        self.body = QtGui.QGraphicsRectItem(QtCore.QRectF(self.x, self.y, self.w, self.h))

    # Set new size
    def set_size(self, w, h):
        valid_value(w)
        valid_value(h)
        self.w = w
        self.h = h
        # Re-create the graphics item with new size
        self.body = QtGui.QGraphicsRectItem(QtCore.QRectF(self.x, self.y, self.w, self.h))

    # Check collision with another entity
    def collision(self, entity):
        # Check if self completely inside entity
        if (self.x <= entity.x and self.x + self.w >= entity.x + entity.w and
                self.y <= entity.y and self.y + self.h >= entity.y + entity.h):
            return 3  # Entity inside
        # Check if self outside entity
        if (self.x > entity.x + entity.w or self.x + self.w < entity.x or
                self.y > entity.y + entity.h or self.y + self.h < entity.y):
            return 1  # Entity outside
        # Else, intersecting
        return 2  # Entity intersects

# Class representing a Hobbit door (inherits from MySquare)
class HobbitDoor(MySquare):
    def __init__(self, x, y, w, h):
        super().__init__(x, y, w, h)
        # Set color specific to door
        self.color = (153, 51, 0)

# Class representing Hobbit home base (inherits from MySquare)
class HobbitHome(MySquare):
    def __init__(self, x, y, w, h):
        super().__init__(x, y, w, h)
        # Set color specific to house
        self.color = (0, 51, 0)

# Class representing a Hobbit window (inherits from MySquare)
class HobbitWindow(MySquare):
    def __init__(self, r, x, y):
        # Initialize as a circle bounding box
        super().__init__(x - r, y - r, 2 * r, 2 * r)
        self.r = r

        # Create ellipse (circle) graphics item
        self.body = QtGui.QGraphicsEllipseItem(QtCore.QRectF(self.x, self.y, self.r * 2, self.r * 2))
        # Horizontal line across the window
        self.lene = QtGui.QGraphicsLineItem(self.x, self.y + self.r, self.x + self.w, self.y + self.r)
        # Vertical line across the window
        self.line = QtGui.QGraphicsLineItem(self.x + self.r, self.y, self.x + self.r, self.y + self.h)

        # Set pen and brush for visual appearance
        self.body.setPen(pg.mkPen("0000ff"))
        self.body.setBrush(pg.mkBrush(pg.mkColor(204, 255, 153)))
        self.lene.setPen(pg.mkPen(200, 100, 100, width=4))
        self.line.setPen(pg.mkPen(200, 200, 100, width=4))

    # Draw window components
    def draw(self, verbBox):
        verbBox.addItem(self.body)
        verbBox.addItem(self.lene)
        verbBox.addItem(self.line)

    # Set radius of the window (circle)
    def set_r(self, r):
        valid_value(r)
        self.w = self.h = 2 * r
        self.x += self.r - r
        self.y += self.r - r
        self.r = r

        # Re-create graphics items with new radius
        self.body = QtGui.QGraphicsEllipseItem(QtCore.QRectF(self.x, self.y, self.r * 2, self.r * 2))
        self.lene = QtGui.QGraphicsLineItem(self.x, self.y + self.r, self.x + self.w, self.y + self.r)
        self.line = QtGui.QGraphicsLineItem(self.x + self.r, self.y, self.x + self.r, self.y + self.h)

        # Set appearance
        self.body.setPen(pg.mkPen("0000ff"))
        self.body.setBrush(pg.mkBrush(pg.mkColor(45, 12, 221)))
        self.lene.setPen(pg.mkPen(200, 100, 100, width=4))
        self.line.setPen(pg.mkPen(200, 200, 100, width=4))

    # Set position of the window
    def set_pos(self, x, y):
        valid_position(x)
        valid_position(y)
        self.x = x - self.r
        self.y = y - self.r

        # Re-create graphics items at new position
        self.body = QtGui.QGraphicsEllipseItem(QtCore.QRectF(self.x, self.y, self.r * 2, self.r * 2))
        self.lene = QtGui.QGraphicsLineItem(self.x, self.y + self.r, self.x + self.w, self.y + self.r)
        self.line = QtGui.QGraphicsLineItem(self.x + self.r, self.y, self.x + self.r, self.y + self.h)

        # Set appearance
        self.body.setPen(pg.mkPen("0000ff"))
        self.body.setBrush(pg.mkBrush(pg.mkColor(45, 12, 221)))
        self.lene.setPen(pg.mkPen(200, 100, 100, width=4))
        self.line.setPen(pg.mkPen(200, 200, 100, width=4))

# Class representing the roof of Hobbit house (inherits from MySquare)
class HobbitRoof(MySquare):
    def __init__(self, x, y, w, h):
        super().__init__(x, y, w, h)
        # Create a triangle (polygon) shape for the roof
        self.body = QtGui.QGraphicsPolygonItem(QtGui.QPolygonF([QtCore.QPointF(self.x, self.y),
                                                                QtCore.QPointF(self.x + self.w / 2, self.y + self.h),
                                                                QtCore.QPointF(self.x + self.w, self.y)]))
        # Set roof color
        self.color = (102, 102, 153)

    # Set new size for roof
    def set_size(self, w, h):
        valid_value(w)
        valid_value(h)
        self.w = w
        self.h = h
        self.body = QtGui.QGraphicsPolygonItem(QtGui.QPolygonF([QtCore.QPointF(self.x, self.y),
                                                                QtCore.QPointF(self.x + self.w / 2, self.y + self.h),
                                                                QtCore.QPointF(self.x + self.w, self.y)]))

    # Set position of the roof
    def set_pos(self, x, y):
        valid_position(x)
        valid_position(y)
        self.x = x
        self.y = y
        self.body = QtGui.QGraphicsPolygonItem(QtGui.QPolygonF([QtCore.QPointF(self.x, self.y),
                                                                QtCore.QPointF(self.x + self.w / 2, self.y + self.h),
                                                                QtCore.QPointF(self.x + self.w, self.y)]))

    # Check if the roof is above an entity
    def upper(self, entity):
        if self.y > entity.y and self.y + self.h > entity.y + entity.h:
            return True
        return False

# Class representing the entire Hobbit House
class HobbitHouse:
    def __init__(self, verb_box):
        # Initialize components
        self.window = HobbitWindow(4, 8, 8)
        self.door = HobbitDoor(16, 0, 3, 8)
        self.body = HobbitHome(0, 0, 20, 20)
        self.roof = HobbitRoof(-5, 20, 30, 10)
        self.vb = verb_box

    # Build and draw the house with collision check
    def build(self):
        # Calculate bounding rectangle for the entire house
        x = min(self.window.x, self.door.x, self.body.x, self.roof.x) - 2
        y = min(self.window.y, self.door.y, self.body.y, self.roof.y) - 2
        w = max(self.window.x + self.window.w - x, self.door.x + self.door.w - x,
                self.body.x + self.body.w - x, self.roof.x + self.roof.w - x) + 2
        h = max(self.window.y + self.window.h - y, self.door.y + self.door.h - y,
                self.body.y + self.body.h - y, self.roof.y + self.roof.h - y) + 2

        # Create a rectangle boundary around the house
        bracket = QtGui.QGraphicsRectItem(QtCore.QRectF(x, y, w, h))

        # Check collision validity
        if self.check():
            print("ok")
            bracket.setPen(pg.mkPen(0, 250, 0, width=4))  # Green border if valid
        else:
            print("bad collision")
            bracket.setPen(pg.mkPen(250, 0, 0, width=4))  # Red border if invalid

        # Draw house components
        self.body.draw(self.vb)
        self.roof.draw(self.vb)
        self.window.draw(self.vb)
        self.door.draw(self.vb)
        self.vb.addItem(bracket)

    # Check collision conditions for the house components
    def check(self):
        if (self.body.collision(self.window) == self.body.collision(self.door) == 3 and
                self.body.collision(self.roof) == 2 and
                self.window.collision(self.door) == self.roof.collision(self.window) == self.roof.collision(self.door) == 1 and
                self.roof.upper(self.body)):
            return True
        return False

    # Setter methods to position and size house components
    def set_roof(self, x, y, w, h):
        self.roof.set_pos(x, y)
        self.roof.set_size(w, h)

    def set_window(self, x, y, r):
        self.window.set_r(r)
        self.window.set_pos(x, y)

    def set_door(self, x, y, w, h):
        self.door.set_pos(x, y)
        self.door.set_size(w, h)

    def set_body(self, x, y, w, h):
        self.body.set_size(w, h)
        self.body.set_pos(x, y)

# Main execution
if __name__ == "__main__":
    app = QtGui.QApplication([])

    # Create PyQtGraph plot window
    win = pg.PlotWidget()
    win.resize(1000, 600)
    win.show()
    pg.setConfigOptions(antialias=True)

    # Get the view box for drawing
    vb = win.getViewBox()
    vb.setAspectLocked(1.0)

    # Instantiate Hobbit House object
    hh = HobbitHouse(vb)

    # Set components' positions and sizes
    hh.set_window(5, 7, 3)
    hh.set_door(12, 0, 4, 6)
    hh.set_roof(-5, 20, 30, 12)
    hh.build()

    # Run application event loop
    sys.exit(app.exec_())
