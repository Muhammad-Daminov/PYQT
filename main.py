import sys
import pymysql 
import pymysql.cursors
from datetime import datetime
from PyQt5.QtWidgets import(QApplication, QMainWindow, QTableWidget, 
                            QTableWidgetItem, QWidget, QVBoxLayout,
                            QHBoxLayout, QLayout, QLineEdit, QPushButton,
                            QComboBox, QLabel, QDateEdit, QMessageBox, QHeaderView, QFrame
                            )
from PyQt5.QtCore import QDate, Qt
from PyQt5.QtGui import QFont, QColor

class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SmartGrid ERP - Full Managment")
        self.setGeometry(50, 100, 1400, 900)

        self.db_sql = {  'host': 'localhost',
            'user': 'root',
            'password': '1234', 
            'database': 'fintrac_db',
            'cursorclass': pymysql.cursors.DictCursor
        }

        self.initUI()
        self.data()

    def initUI(self):
        self.win = QWidget()
        self.setCentralWidget(self.win)
        self.main_lay = QVBoxLayout(self.win)
        self.main_lay.setContentsMargins(15, 15, 15,15)
        self.main_lay.setSpacing(15)

        in_frame = QFrame()
        in_frame.setStyleSheet("background-color: white; border-radius: 10px; border: 1px solid #3f3f3f")
        
        in_h_lay = QHBoxLayout(in_frame)
        in_style = "padding: 5px; border: 1px solid  #3f3f3f; border-radius: 5px; background-color: #f5f6fa; "

        self.izoh_in = QLineEdit()
        self.izoh_in.setPlaceholderText("Izoh...")
        self.izoh_in.setStyleSheet(in_style)

        self.money_in = QLineEdit()
        self.money_in.setPlaceholderText("sum...")
        self.money_in.setStyleSheet(in_style)

        self.in_out = QComboBox()
        self.in_out.addItems(["Kirim", "Chiqim"])
        self.in_out.setStyleSheet(in_style)

        self.pay = QComboBox()
        self.pay.addItems(["Naqd", "Karta", "Click"])
        self.pay.setStyleSheet(in_style)

        self.add_btn = QPushButton("➕ Saqlash")
        self.add_btn.setStyleSheet("background-color: #27ae60; color: white; font-weight: 1000; padding: 10; border-radius: 5px")
        self.add_btn.clicked.connect(self.add_information)

        in_h_lay.addWidget(self.izoh_in, 3)
        in_h_lay.addWidget(self.money_in, 1)
        in_h_lay.addWidget(self.in_out, 1)
        in_h_lay.addWidget(self.pay, 1)
        in_h_lay.addWidget(self.add_btn, 1)

        filter_frame = QFrame()
        filter_frame.setStyleSheet("background-color: #f8f9fa; border-radius: 10px; border: 1px solid #dcdde1;")
        filter_h_lay= QHBoxLayout(filter_frame)


        today = QDate.currentDate()

        self.date_from = QDateEdit(calendarPopup=True)
        self.date_from.setDate(today)
        self.date_from.setStyleSheet(in_style)

        self.date_to = QDateEdit(calendarPopup=True)
        self.date_to.setDate(today)
        self.date_from.setStyleSheet(in_style)

        self.filter_pay = QComboBox()
        self.filter_pay.addItems(["all", "Naqd", "Karta", "Click"])
        self.filter_pay.setStyleSheet(in_style)

        self.filter_in_out = QComboBox()
        self.filter_in_out.addItems(["Hammasi", "Kirim", "Chiqim"])
        self.filter_in_out.setStyleSheet(in_style)

        self.search_btn = QPushButton("Filter")
        self.search_btn.setStyleSheet("background-color: #333ff3 ; color: white; font-weight: bold; border-radius: 5px; padding: 8px;")
        self.search_btn.clicked.connect(self.data)

        self.delete_btn = QPushButton("Ochirish")
        self.delete_btn.setStyleSheet("background-color: #c0392b; color: white; font-weight: bold; border-radius: 5px; padding: 8px;")
        self.delete_btn.clicked.connect(self.del_information)

        filter_h_lay.addWidget(QLabel("📅 Dan:"))
        filter_h_lay.addWidget(self.date_from)
        
        filter_h_lay.addWidget(QLabel("Gacha:"))
        filter_h_lay.addWidget(self.date_to)

        filter_h_lay.addWidget(self.filter_pay)
        filter_h_lay.addWidget(self.filter_in_out)
        filter_h_lay.addWidget(self.search_btn)
        filter_h_lay.addWidget(self.delete_btn)


        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Sana", "Tolov", "Tolov turi", "Izoh", "Summa"])
        self.table.setColumnHidden(0, True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.main_lay.addWidget(self.table)



        self.summary_card = QFrame()
        self.summary_card.setStyleSheet("background-color: black; border-radius: 15px;")
        summary_lay = QHBoxLayout(self.summary_card)
        self.status_lbl = QLabel("Hisoblanmoqda...")
        self.status_lbl.setStyleSheet("color: white; font-size: 25px; font-weight: bold; padding: 10px;")
        summary_lay.addWidget(self.status_lbl, alignment=Qt.AlignCenter)

        self.main_lay.addWidget(in_frame)
        self.main_lay.addWidget(filter_frame)
        self.main_lay.addWidget(self.table)
        self.main_lay.addWidget(self.summary_card)

        

        # self.main_lay.addWidget(in_frame)
        # self.main_lay.addStretch()         


        



    def data(self):
        try:
            conect = pymysql.connect(**self.db_sql)
            with conect.cursor() as cursor:
                sql = "SELECT * FROM finance_records WHERE date_val BETWEEN %s AND %s"
                parametrs = [self.date_from.date().toPyDate(), self.date_to.date().toPyDate()]
                if self.filter_pay.currentText() != "all":
                    sql += " AND payment_type = %s"
                    parametrs.append(self.filter_pay.currentText())

                if self.filter_in_out.currentText() != "Hammasi":
                    sql += " AND op_type = %s"
                    parametrs.append(self.filter_in_out.currentText())

                sql += " ORDER BY date_val DESC"

                cursor.execute(sql, parametrs)
                rows = cursor.fetchall()
                

                self.table.setRowCount(0)
                kirim, chiqim = 0, 0

                for i, row in enumerate(rows):
                    self.table.insertRow(i)
                    self.table.setItem(i, 0, QTableWidgetItem(str(row['id'])) )
                    self.table.setItem(i, 1, QTableWidgetItem(str(row['date_val'])))
                    self.table.setItem(i, 2, QTableWidgetItem(str(row['payment_type'])))

                    op_item = QTableWidgetItem(row['op_type'])
                    val = float(row['amount'])

                    if row['op_type'] == "Kirim":
                        op_item.setForeground(QColor("#3ce709ba"))
                        kirim += val
                    else:
                        op_item.setForeground(QColor("#d40909e3"))
                        chiqim += val

                    self.table.setItem(i, 3, op_item)
                    self.table.setItem(i, 4, QTableWidgetItem(row['category']))
                    self.table.setItem(i, 5, QTableWidgetItem(f"{val:,.0f}")) 
                    
                self.status_lbl.setText(f"KIRIM: {kirim:,.0f} | CHIQIM: {chiqim:,.0f} | BALANS: {kirim-chiqim:,.0f} so'm")
            conect.close()
        except Exception as e: print(f"Xato: {e}")



    def add_information(self):
        try:
            money = self.money_in.text()
            izoh = self.izoh_in.text()
            
            # Ma'lumot to'liqligini tekshirish
            if not money or not izoh:
                QMessageBox.warning(self, "Diqqat", "Izoh va Summa maydonlarini to'ldiring!")
                return
                
            conn = pymysql.connect(**self.db_sql)
            with conn.cursor() as cursor:
                # 5 ta ustun: date_val, payment_type, op_type, category, amount
                sql = "INSERT INTO finance_records (date_val, payment_type, op_type, category, amount) VALUES (%s, %s, %s, %s, %s)"
                
                # 5 ta qiymat yuboramiz
                cursor.execute(sql, (
                    datetime.now().date(), 
                    self.pay.currentText(), 
                    self.in_out.currentText(), # Kirim/Chiqim tanlovi
                    izoh, 
                    float(money)
                ))
                conn.commit()
                conn.close()

            # Inputlarni tozalash
            self.izoh_in.clear()
            self.money_in.clear()
            
            # Jadvalni yangilash
            self.data()
            QMessageBox.information(self, "Muvaffaqiyatli", "Ma'lumot saqlandi!")
            
        except ValueError:
            QMessageBox.critical(self, "Xato", "Summa maydoniga faqat son kiriting!")
        except Exception as e:
            QMessageBox.critical(self, "Xato", str(e))


    def del_information(self):

        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Diqqat", "OChirish uchun qatorni tanlang!")
            return
        record_id  = self.table.item(current_row, 0).text()
        reply = QMessageBox.question(self, "Tasdiqlash", 'Ushbu malumotni ochirishni xahlaysizmi? ', QMessageBox.Yes  | QMessageBox.No)

        if reply == QMessageBox.Yes:
            try:
                conn = pymysql.connect(**self.db_sql)
                with conn.cursor() as cursor:
                    cursor.execute("DELETE FROM finance_records WHERE id = %s", (record_id,))
                conn.commit()
                conn.close()
                self.data()
                QMessageBox.information(self, "Muvaffaqiyatli", "Malumot ochirildi!")
            except Exception as e:
                QMessageBox.critical(self, "Xatolik", f"Ochirishda Xato: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    win = MyWindow()
    win.show()
    sys.exit(app.exec_())