import json 
from PyQt5.QtWidgets import *

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.v_main_lay  = QVBoxLayout()
        self.setWindowTitle("Yangi kino qoshish")
        self.setGeometry(650, 300, 450,300)
        style_in =" padding: 5px; border: 1px solid  #3f3f3f; border-radius: 5px; background-color: #f5f6fa; "


        self.h_nomi_lay = QHBoxLayout()
        self.h_rejissor_lay = QHBoxLayout()
        self.h_yili_lay = QHBoxLayout()
        self.h_janr_lay = QHBoxLayout()
        

        self.nomi_lbl = QLabel("Film nomi ")
        self.rejissor_lbl = QLabel("Rejissor")
        self.yili_lbl = QLabel("Yili")
        self.janr_lbl = QLabel("Janr")

        self.edit_nomi = QLineEdit()
        self.edit_rejissor = QLineEdit()
        self.edit_yili = QLineEdit()
        self.edit_janr = QLineEdit()

        self.nomi_lbl.setFixedWidth(70)
        self.rejissor_lbl.setFixedWidth(70)
        self.yili_lbl.setFixedWidth(70)
        self.janr_lbl.setFixedWidth(70)


        self.btn_add = QPushButton("Qo'shish")
        self.btn_add.clicked.connect(self.data)
        self.btn_add.setStyleSheet("padding: 10px; border: 2px solid  #3f3f3f; border-radius: 15px; background-color: lightblue; ")


        self.nomi_lbl.setStyleSheet(style_in)
        self.rejissor_lbl.setStyleSheet(style_in)
        self.yili_lbl.setStyleSheet(style_in)
        self.janr_lbl.setStyleSheet(style_in)

        self.h_nomi_lay.addWidget(self.nomi_lbl)
        self.h_nomi_lay.addWidget(self.edit_nomi)

        self.h_rejissor_lay.addWidget(self.rejissor_lbl)
        self.h_rejissor_lay.addWidget(self.edit_rejissor)

        self.h_yili_lay.addWidget(self.yili_lbl)
        self.h_yili_lay.addWidget(self.edit_yili)

        self.h_janr_lay.addWidget(self.janr_lbl)
        self.h_janr_lay.addWidget(self.edit_janr)

        self.v_main_lay.addLayout(self.h_nomi_lay)
        self.v_main_lay.addLayout(self.h_rejissor_lay)
        self.v_main_lay.addLayout(self.h_yili_lay)
        self.v_main_lay.addLayout(self.h_janr_lay)

        self.v_main_lay.addStretch()
        self.v_main_lay.addWidget(self.btn_add)

        self.setLayout(self.v_main_lay)







    def data(self):
        name = self.edit_nomi.text()
        author = self.edit_rejissor.text()
        year= self.edit_yili.text()
        genre = self.edit_janr.text()

        if name and author and year and genre:
            if year.isdigit():
                new_movie = {
                    "Title": name,
                    "Director": author,
                    "Year": year,
                    "Genre": genre
                }

                try:
                    with open("movie.json", "r") as f:
                        movies = json.load(f)
                except: 
                    movies = []

                movies.append(new_movie)

                with open("movie.json", "w") as f:
                    json.dump(movies, f, indent=4)

                QMessageBox.information(self,"Malumot", "Kino muvaffaqiyatli yuklandi!")
                self.edit_nomi.clear()
                self.edit_rejissor.clear()
                self.edit_yili.clear()
                self.edit_janr.clear()

            else:
                QMessageBox.warning(self, "Warning", "Yil bolimi raqam bolshi kere")
                
        else:
            QMessageBox.warning(self,"Warning", "Barcha malumotlarni toldiring!")

        

            


        
        

app = QApplication([])
win = MyWindow()
win.show()
app.exec_()
