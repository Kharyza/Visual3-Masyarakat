# This Python file uses the following encoding: utf-8
import sys

from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class DataKeluarga(QWidget):
    def __init__(self, parent = None):
        super().__init__(parent)
        ui_file = QFile("DataKeluarga.ui")
        # setelah menampung main.ui dibuka dan tidak bisa di edit
        ui_file.open(QFile.ReadOnly)
        # membuat object loader ui
        loader = QUiLoader()
        self.formKeluarga = loader.load(ui_file, self)
        ui_file.close()

        self.crud = my_cruddb()
        self.formKeluarga.pushButton.clicked.connect(self.doSimpanKeluarga)
        self.formKeluarga.pushButton_4.clicked.connect(self.doUbahKeluarga)
        self.formKeluarga.pushButton_2.clicked.connect(self.doHapusKeluarga)
        self.formKeluarga.pushButton_3.clicked.connect(self.doBersihKeluarga)

        # isi combobox FK (id_usaha & dibuat_oleh)
        self.muatComboUsaha()
        self.muatComboAdmin()
        self.tampilData()

    def muatComboUsaha(self):
        cb = self.formKeluarga.iDUSAHAComboBox
        cb.clear()
        cb.addItem("— pilih usaha —", None)
        for r in self.crud.listUsaha():
            cb.addItem(f'{r["nama_usaha"]} (ID: {r["id_usaha"]})', r["id_usaha"])

    def muatComboAdmin(self):
        cb = self.formKeluarga.dIBUATOLEHComboBox
        cb.clear()
        cb.addItem("— pilih admin —", None)
        for r in self.crud.listAdmin():
            cb.addItem(f'{r["username"]} (ID: {r["id_admin"]})', r["id_admin"])

    def doSimpanKeluarga(self):
        tempNamaKK     = self.formKeluarga.nAMAKEPALAKELUARGALineEdit.text()
        tempAlamat     = self.formKeluarga.aLAMATLineEdit.text()
        tempJumlah     = self.formKeluarga.jUMLAHANGGOTASpinBox.value()
        tempStatus     = self.formKeluarga.sTATUSEKONOMIComboBox.currentText()
        tempIDUsaha    = self.formKeluarga.iDUSAHAComboBox.currentData()
        tempDibuatOleh = self.formKeluarga.dIBUATOLEHComboBox.currentData()
        self.crud.simpanKeluarga(tempNamaKK, tempAlamat, tempJumlah, tempStatus, tempIDUsaha, tempDibuatOleh)
        self.tampilData()

    def doUbahKeluarga(self):
        tempIDKel      = self.formKeluarga.iDKELUARGALineEdit.text()
        tempNamaKK     = self.formKeluarga.nAMAKEPALAKELUARGALineEdit.text()
        tempAlamat     = self.formKeluarga.aLAMATLineEdit.text()
        tempJumlah     = self.formKeluarga.jUMLAHANGGOTASpinBox.value()
        tempStatus     = self.formKeluarga.sTATUSEKONOMIComboBox.currentText()
        tempIDUsaha    = self.formKeluarga.iDUSAHAComboBox.currentData()
        tempDibuatOleh = self.formKeluarga.dIBUATOLEHComboBox.currentData()
        self.crud.ubahKeluarga(tempIDKel, tempNamaKK, tempAlamat, tempJumlah, tempStatus, tempIDUsaha, tempDibuatOleh)

    def doHapusKeluarga(self):
        tempIDKel = self.formKeluarga.iDKELUARGALineEdit.text()
        self.crud.hapusKeluarga(tempIDKel)

    def doBersihKeluarga(self):
        self.formKeluarga.iDKELUARGALineEdit.clear()
        self.formKeluarga.nAMAKEPALAKELUARGALineEdit.clear()
        self.formKeluarga.aLAMATLineEdit.clear()
        self.formKeluarga.jUMLAHANGGOTASpinBox.setValue(0)
        self.formKeluarga.sTATUSEKONOMIComboBox.setCurrentIndex(0)
        self.formKeluarga.iDUSAHAComboBox.setCurrentIndex(0)
        self.formKeluarga.dIBUATOLEHComboBox.setCurrentIndex(0)

    def tampilData(self):
        baris = self.crud.dataKeluarga()
        print(baris)
        self.formKeluarga.tabelKeluarga.setRowCount(0)
        for r in baris:
            i = self.formKeluarga.tabelKeluarga.rowCount()
            self.formKeluarga.tabelKeluarga.insertRow(i)
            self.formKeluarga.tabelKeluarga.setItem(i,0,QTableWidgetItem(str(r["id_keluarga"])))
            self.formKeluarga.tabelKeluarga.setItem(i,1,QTableWidgetItem(r["nama_kepala_keluarga"] or ""))
            self.formKeluarga.tabelKeluarga.setItem(i,2,QTableWidgetItem(r["alamat"] or ""))
            self.formKeluarga.tabelKeluarga.setItem(i,3,QTableWidgetItem(str(r["jumlah_anggota"]) if r["jumlah_anggota"] is not None else ""))
            self.formKeluarga.tabelKeluarga.setItem(i,4,QTableWidgetItem(r["status_ekonomi"] or ""))
            self.formKeluarga.tabelKeluarga.setItem(i,5,QTableWidgetItem(str(r["id_usaha"]) if r["id_usaha"] is not None else ""))
