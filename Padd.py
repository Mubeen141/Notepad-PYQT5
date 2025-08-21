#Notepad PyQT5
#Mubeen Ahmed Jawad
#mubeenjawad87@gmail.com


import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QStandardItemModel, QStandardItem, QIcon
from PyQt5.QtWidgets import (
    QFileDialog, QMessageBox, QDialog, QApplication, QVBoxLayout,
    QProgressDialog, QPushButton, QMainWindow, QInputDialog, QTableWidgetItem,
    QLineEdit, QComboBox, QDialogButtonBox, QLabel, QTextEdit)
from PyQt5.uic import loadUi
from PyQt5 import QtWidgets
import os


class MainMenu(QMainWindow):
    existing_instance = None  # main menu class

    def __init__(self):
        super(MainMenu, self).__init__()

        self.projectname = None
        current_dir = os.path.dirname(os.path.abspath(__file__))
        ui_file = os.path.join(current_dir, 'PADD(ui).ui')
        loadUi(ui_file, self)

        MainMenu.existing_instance = self


app = QApplication(sys.argv)
w = MainMenu()
w.show()
app.exec()