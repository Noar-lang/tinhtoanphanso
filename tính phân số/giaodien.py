# Tương ứng với giaodien.ui. Tạo lại bằng: pyuic6 giaodien.ui -o giaodien.py
from PyQt6 import QtCore, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.setWindowTitle("Tính phân số")
        MainWindow.resize(400, 300)
        MainWindow.setStyleSheet("* { font-size: 15px; }")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        luoi = QtWidgets.QGridLayout(self.centralwidget)

        def them(ten, widget, hang, cot, rong=1):
            widget.setObjectName(ten)
            setattr(self, ten, widget)
            luoi.addWidget(widget, hang, cot, 1, rong)

        def duong_ke():
            ke = QtWidgets.QFrame()
            ke.setFrameShape(QtWidgets.QFrame.Shape.HLine)
            ke.setFrameShadow(QtWidgets.QFrame.Shadow.Sunken)
            return ke

        them("lbl1", QtWidgets.QLabel("Phân số 1"), 0, 0, 2)
        them("lbl2", QtWidgets.QLabel("Phân số 2"), 0, 2, 2)
        them("txtTu1", QtWidgets.QLineEdit(), 1, 0, 2)
        them("txtTu2", QtWidgets.QLineEdit(), 1, 2, 2)
        them("gach1", duong_ke(), 2, 0, 2)
        them("gach2", duong_ke(), 2, 2, 2)
        them("txtMau1", QtWidgets.QLineEdit(), 3, 0, 2)
        them("txtMau2", QtWidgets.QLineEdit(), 3, 2, 2)
        them("btnCong", QtWidgets.QPushButton("+"), 4, 0)
        them("btnTru", QtWidgets.QPushButton("-"), 4, 1)
        them("btnNhan", QtWidgets.QPushButton("×"), 4, 2)
        them("btnChia", QtWidgets.QPushButton("÷"), 4, 3)
        them("lblKetQua", QtWidgets.QLabel("Kết quả:"), 5, 0, 4)
        self.lblKetQua.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        them("btnXoa", QtWidgets.QPushButton("Xóa"), 6, 0, 4)
        MainWindow.setCentralWidget(self.centralwidget)
