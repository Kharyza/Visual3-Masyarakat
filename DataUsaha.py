# This Python file uses the following encoding: utf-8
import sys

from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class DataUsaha(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        ui_file = QFile("DataUsaha.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.formUsaha = loader.load(ui_file, self)
        ui_file.close()

        self.crud = my_cruddb()
        self.formUsaha.pushButton.clicked.connect(self.doSimpanUsaha)
        self.formUsaha.pushButton_4.clicked.connect(self.doUbahUsaha)
        self.formUsaha.pushButton_2.clicked.connect(self.doHapusUsaha)
        self.formUsaha.pushButton_3.clicked.connect(self.doBersihUsaha)

        self.tampilData()

    def doSimpanUsaha(self):
        tempNamaUsaha    = self.formUsaha.nAMAUSAHALineEdit.text()
        tempLokasi       = self.formUsaha.lOKASILineEdit.text()
        tempTahunBerdiri = self.formUsaha.tAHUNBERDIRISpinBox.value()
        tempJumlahBuruh  = self.formUsaha.jUMLAHBURUHSpinBox.value()
        tempPendapatan   = self.formUsaha.pENDAPATANLineEdit.text()

        self.crud.simpanUsaha(
            tempNamaUsaha,
            tempLokasi,
            tempTahunBerdiri,
            tempJumlahBuruh,
            tempPendapatan
        )
        self.tampilData()

    def doUbahUsaha(self):
        tempIDUsaha      = self.formUsaha.iDUSAHALineEdit.text()
        tempNamaUsaha    = self.formUsaha.nAMAUSAHALineEdit.text()
        tempLokasi       = self.formUsaha.lOKASILineEdit.text()
        tempTahunBerdiri = self.formUsaha.tAHUNBERDIRISpinBox.value()
        tempJumlahBuruh  = self.formUsaha.jUMLAHBURUHSpinBox.value()
        tempPendapatan   = self.formUsaha.pENDAPATANLineEdit.text()

        self.crud.ubahUsaha(
            tempIDUsaha,
            tempNamaUsaha,
            tempLokasi,
            tempTahunBerdiri,
            tempJumlahBuruh,
            tempPendapatan
        )

    def doHapusUsaha(self):
        tempIDUsaha = self.formUsaha.iDUSAHALineEdit.text()
        self.crud.hapusUsaha(tempIDUsaha)

    def doBersihUsaha(self):
        self.formUsaha.iDUSAHALineEdit.clear()
        self.formUsaha.nAMAUSAHALineEdit.clear()
        self.formUsaha.lOKASILineEdit.clear()
        self.formUsaha.tAHUNBERDIRISpinBox.setValue(2025)
        self.formUsaha.jUMLAHBURUHSpinBox.setValue(0)
        self.formUsaha.pENDAPATANLineEdit.clear()

    def tampilData(self):
        baris = self.crud.dataUsaha()
        print(baris)
        self.formUsaha.tableWidget.setRowCount(0)
        for r in baris:
            i = self.formUsaha.tableWidget.rowCount()
            self.formUsaha.tableWidget.insertRow(i)
            self.formUsaha.tableWidget.setItem(i,0,QTableWidgetItem(r["nama_usaha"] if r["nama_usaha"] is not None else ""))
            self.formUsaha.tableWidget.setItem(i,1,QTableWidgetItem(str(r["id_usaha"])))
            self.formUsaha.tableWidget.setItem(i,2,QTableWidgetItem(r["lokasi"] if r["lokasi"] is not None else ""))
            self.formUsaha.tableWidget.setItem(i,3,QTableWidgetItem(str(r["tahun_berdiri"]) if r["tahun_berdiri"] is not None else ""))
            self.formUsaha.tableWidget.setItem(i,4,QTableWidgetItem(str(r["jumlah_buruh"]) if r["jumlah_buruh"] is not None else ""))
            self.formUsaha.tableWidget.setItem(i,5,QTableWidgetItem(str(r["pendapatan_bulanan"]) if r["pendapatan_bulanan"] is not None else ""))
