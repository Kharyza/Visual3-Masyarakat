# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QWidget, QTableWidgetItem
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import my_cruddb

class Pendampingan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        ui_file = QFile("Pendampingan.ui")
        # setelah menampung main.ui dibuka dan tidak bisa di edit
        ui_file.open(QFile.ReadOnly)
        # membuat object loader ui
        loader = QUiLoader()
        self.formPendampingan = loader.load(ui_file, self)
        ui_file.close()

        self.crud = my_cruddb()

        self.formPendampingan.pushButton.clicked.connect(self.doSimpanPendampingan)
        self.formPendampingan.pushButton_4.clicked.connect(self.doUbahPendampingan)
        self.formPendampingan.pushButton_2.clicked.connect(self.doHapusPendampingan)
        self.formPendampingan.pushButton_3.clicked.connect(self.doBersihPendampingan)


        self.muatComboUsaha()
        self.muatComboAdmin()

        self.tampilData()

    def muatComboUsaha(self):
        cb = self.formPendampingan.comboBox
        cb.clear()
        cb.addItem("— pilih usaha —", None)
        for r in self.crud.listUsaha():
            cb.addItem(f'{r["nama_usaha"]} (ID: {r["id_usaha"]})', r["id_usaha"])

    def muatComboAdmin(self):
        cb = self.formPendampingan.comboBox_2
        cb.clear()
        cb.addItem("— pilih admin —", None)
        for r in self.crud.listAdmin():
            cb.addItem(f'{r["username"]} (ID: {r["id_admin"]})', r["id_admin"])

    # ===== Tombol =====
    def doSimpanPendampingan(self):
        nama_program       = self.formPendampingan.nAMAPROGRAMLineEdit.text()
        tanggal_mulai      = self.formPendampingan.tANGGALSELESAIDateEdit.date().toString("yyyy-MM-dd")
        tanggal_selesai    = self.formPendampingan.tANGGALSELESAIDateEdit_2.date().toString("yyyy-MM-dd")
        lembaga_pendamping = self.formPendampingan.lEMBAGAPENDAMPINGLineEdit.text()
        id_usaha           = self.formPendampingan.comboBox.currentData()
        dibuat_oleh        = self.formPendampingan.comboBox_2.currentData()

        self.crud.simpanPendampingan(
            nama_program, tanggal_mulai, tanggal_selesai,
            lembaga_pendamping, id_usaha, dibuat_oleh
        )
        self.tampilData()

    def doUbahPendampingan(self):
        nama_program       = self.formPendampingan.nAMAPROGRAMLineEdit.text()
        tanggal_mulai      = self.formPendampingan.tANGGALSELESAIDateEdit.date().toString("yyyy-MM-dd")
        tanggal_selesai    = self.formPendampingan.tANGGALSELESAIDateEdit_2.date().toString("yyyy-MM-dd")
        lembaga_pendamping = self.formPendampingan.lEMBAGAPENDAMPINGLineEdit.text()
        id_usaha           = self.formPendampingan.comboBox.currentData()
        dibuat_oleh        = self.formPendampingan.comboBox_2.currentData()

        self.crud.ubahPendampingan(
            nama_program, tanggal_mulai, tanggal_selesai,
            lembaga_pendamping, id_usaha, dibuat_oleh
        )

    def doHapusPendampingan(self):
        nama_program = self.formPendampingan.nAMAPROGRAMLineEdit.text()
        self.crud.hapusPendampingan(nama_program)

    def doBersihPendampingan(self):
        self.formPendampingan.nAMAPROGRAMLineEdit.clear()
        self.formPendampingan.lEMBAGAPENDAMPINGLineEdit.clear()
        self.formPendampingan.comboBox.setCurrentIndex(0)
        self.formPendampingan.comboBox_2.setCurrentIndex(0)


    def tampilData(self):
        baris = self.crud.dataPendampingan()
        print(baris)
        self.formPendampingan.tableWidget.setRowCount(0)
        for r in baris:
            i = self.formPendampingan.tableWidget.rowCount()
            self.formPendampingan.tableWidget.insertRow(i)
            self.formPendampingan.tableWidget.setItem(i,0,QTableWidgetItem(r.get("nama_program","")))
            self.formPendampingan.tableWidget.setItem(i,1,QTableWidgetItem(r.get("tanggal_mulai","") or ""))
            self.formPendampingan.tableWidget.setItem(i,2,QTableWidgetItem(r.get("tanggal_selesai","") or ""))
            self.formPendampingan.tableWidget.setItem(i,3,QTableWidgetItem(r.get("lembaga_pendamping","") or ""))
            self.formPendampingan.tableWidget.setItem(i,4,QTableWidgetItem("" if r.get("id_usaha")    is None else str(r["id_usaha"])))
            self.formPendampingan.tableWidget.setItem(i,5,QTableWidgetItem("" if r.get("dibuat_oleh") is None else str(r["dibuat_oleh"])))
