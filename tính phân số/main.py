import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from giaodien import Ui_MainWindow
import xuly


class CuaSo(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.btnCong.clicked.connect(lambda: self.tinh(xuly.cong, "+"))
        self.btnTru.clicked.connect(lambda: self.tinh(xuly.tru, "-"))
        self.btnNhan.clicked.connect(lambda: self.tinh(xuly.nhan, "×"))
        self.btnChia.clicked.connect(lambda: self.tinh(xuly.chia, "÷"))
        self.btnXoa.clicked.connect(self.xoa)

    def tinh(self, phep_tinh, dau):
        try:
            # 1. Lấy chuỗi từ giao diện, chuyển thành list
            a = xuly.chuyen_list(self.txtTu1.text(), self.txtMau1.text())
            b = xuly.chuyen_list(self.txtTu2.text(), self.txtMau2.text())
            # 2. Tính trên list
            kq = phep_tinh(a, b)
            # 3. Chuyển list thành chuỗi rồi in ra giao diện
            self.lblKetQua.setText(
                f"Kết quả: {xuly.chuyen_chuoi(a)} {dau} "
                f"{xuly.chuyen_chuoi(b)} = {xuly.chuyen_chuoi(kq)}")
        except ValueError as loi:
            self.lblKetQua.setText("Kết quả:")
            QMessageBox.warning(self, "Lỗi", str(loi))

    def xoa(self):
        for o in (self.txtTu1, self.txtMau1, self.txtTu2, self.txtMau2):
            o.clear()
        self.lblKetQua.setText("Kết quả:")
        self.txtTu1.setFocus()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = CuaSo()
    cua_so.show()
    sys.exit(app.exec())
