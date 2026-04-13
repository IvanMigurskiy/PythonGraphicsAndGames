# Мигурский Иван М8О-110Б
# Виджет и менеджер размещения (Widget and Layout Manager)

import sys
from PyQt5.QtWidgets import (QWidget, QPushButton,
                             QHBoxLayout, QVBoxLayout, QApplication)

# Example class demonstrating layout management
class Example(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # Create two buttons
        okButton = QPushButton("OK")
        cancelButton = QPushButton("remove")

        # Create horizontal box layout
        hbox = QHBoxLayout()
        # Create two vertical box layouts
        vbox1 = QVBoxLayout()
        vbox2 = QVBoxLayout()

        # Add vertical layouts to horizontal layout
        hbox.addLayout(vbox1)
        hbox.addLayout(vbox2)

        # Add OK button to first vertical layout
        vbox1.addWidget(okButton)
        # Add remove button to second vertical layout
        vbox2.addWidget(cancelButton)

        # Define a function to move the cancel button
        def remove():
            # Remove cancelButton from vbox2
            vbox2.removeWidget(cancelButton)
            # Add cancelButton to vbox1
            vbox1.addWidget(cancelButton)

        # Connect the cancel button's click event to the remove function
        cancelButton.clicked.connect(remove)

        # Set the main layout of the widget
        self.setLayout(hbox)

        # Set window geometry and title
        self.setGeometry(300, 300, 300, 150)
        self.setWindowTitle('Buttons')
        self.show()

# Main function to run the application
def main():
    app = QApplication(sys.argv)
    ex = Example()
    sys.exit(app.exec_())

# Entry point of the script
if __name__ == '__main__':
    main()
