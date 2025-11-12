# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Kesejahteraan.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpinBox, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(560, 627)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(70, 20, 297, 241))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iDKELUARGALabel = QLabel(self.formLayoutWidget)
        self.iDKELUARGALabel.setObjectName(u"iDKELUARGALabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iDKELUARGALabel)

        self.comboBox = QComboBox(self.formLayoutWidget)
        self.comboBox.setObjectName(u"comboBox")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboBox)

        self.tAHUNLabel = QLabel(self.formLayoutWidget)
        self.tAHUNLabel.setObjectName(u"tAHUNLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.tAHUNLabel)

        self.tAHUNSpinBox = QSpinBox(self.formLayoutWidget)
        self.tAHUNSpinBox.setObjectName(u"tAHUNSpinBox")
        self.tAHUNSpinBox.setMinimum(1900)
        self.tAHUNSpinBox.setMaximum(2100)
        self.tAHUNSpinBox.setValue(2025)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.tAHUNSpinBox)

        self.pENGHASILANBLNLabel = QLabel(self.formLayoutWidget)
        self.pENGHASILANBLNLabel.setObjectName(u"pENGHASILANBLNLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.pENGHASILANBLNLabel)

        self.pENGHASILANBLNLineEdit = QLineEdit(self.formLayoutWidget)
        self.pENGHASILANBLNLineEdit.setObjectName(u"pENGHASILANBLNLineEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.pENGHASILANBLNLineEdit)

        self.pENDIDIKANANAKLabel = QLabel(self.formLayoutWidget)
        self.pENDIDIKANANAKLabel.setObjectName(u"pENDIDIKANANAKLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.pENDIDIKANANAKLabel)

        self.pENDIDIKANANAKLineEdit = QLineEdit(self.formLayoutWidget)
        self.pENDIDIKANANAKLineEdit.setObjectName(u"pENDIDIKANANAKLineEdit")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.pENDIDIKANANAKLineEdit)

        self.sTATUSRUMAHLabel = QLabel(self.formLayoutWidget)
        self.sTATUSRUMAHLabel.setObjectName(u"sTATUSRUMAHLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.sTATUSRUMAHLabel)

        self.sTATUSRUMAHComboBox = QComboBox(self.formLayoutWidget)
        self.sTATUSRUMAHComboBox.addItem("")
        self.sTATUSRUMAHComboBox.addItem("")
        self.sTATUSRUMAHComboBox.setObjectName(u"sTATUSRUMAHComboBox")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.sTATUSRUMAHComboBox)

        self.kATEGORIIPMLabel = QLabel(self.formLayoutWidget)
        self.kATEGORIIPMLabel.setObjectName(u"kATEGORIIPMLabel")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.kATEGORIIPMLabel)

        self.kATEGORIIPMComboBox = QComboBox(self.formLayoutWidget)
        self.kATEGORIIPMComboBox.addItem("")
        self.kATEGORIIPMComboBox.addItem("")
        self.kATEGORIIPMComboBox.addItem("")
        self.kATEGORIIPMComboBox.addItem("")
        self.kATEGORIIPMComboBox.setObjectName(u"kATEGORIIPMComboBox")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.kATEGORIIPMComboBox)

        self.dIBUATOLEHLabel = QLabel(self.formLayoutWidget)
        self.dIBUATOLEHLabel.setObjectName(u"dIBUATOLEHLabel")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.LabelRole, self.dIBUATOLEHLabel)

        self.comboBox_2 = QComboBox(self.formLayoutWidget)
        self.comboBox_2.setObjectName(u"comboBox_2")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.comboBox_2)


        self.verticalLayout.addWidget(self.formLayoutWidget)

        self.formLayoutWidget_2 = QWidget(Form)
        self.formLayoutWidget_2.setObjectName(u"formLayoutWidget_2")
        self.formLayoutWidget_2.setGeometry(QRect(100, 280, 171, 80))
        self.horizontalLayoutButtons = QHBoxLayout(self.formLayoutWidget_2)
        self.horizontalLayoutButtons.setObjectName(u"horizontalLayoutButtons")
        self.horizontalLayoutButtons.setContentsMargins(0, 0, 0, 0)
        self.pushButton = QPushButton(self.formLayoutWidget_2)
        self.pushButton.setObjectName(u"pushButton")

        self.horizontalLayoutButtons.addWidget(self.pushButton)

        self.pushButton_2 = QPushButton(self.formLayoutWidget_2)
        self.pushButton_2.setObjectName(u"pushButton_2")

        self.horizontalLayoutButtons.addWidget(self.pushButton_2)

        self.pushButton_3 = QPushButton(self.formLayoutWidget_2)
        self.pushButton_3.setObjectName(u"pushButton_3")

        self.horizontalLayoutButtons.addWidget(self.pushButton_3)

        self.pushButton_4 = QPushButton(self.formLayoutWidget_2)
        self.pushButton_4.setObjectName(u"pushButton_4")

        self.horizontalLayoutButtons.addWidget(self.pushButton_4)


        self.verticalLayout.addWidget(self.formLayoutWidget_2)

        self.tableWidget = QTableWidget(Form)
        if (self.tableWidget.columnCount() < 7):
            self.tableWidget.setColumnCount(7)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(80, 380, 256, 192))

        self.verticalLayout.addWidget(self.tableWidget)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iDKELUARGALabel.setText(QCoreApplication.translate("Form", u"ID KELUARGA", None))
        self.tAHUNLabel.setText(QCoreApplication.translate("Form", u"TAHUN", None))
        self.pENGHASILANBLNLabel.setText(QCoreApplication.translate("Form", u"PENGHASILAN / BLN", None))
        self.pENDIDIKANANAKLabel.setText(QCoreApplication.translate("Form", u"PENDIDIKAN ANAK", None))
        self.sTATUSRUMAHLabel.setText(QCoreApplication.translate("Form", u"STATUS RUMAH", None))
        self.sTATUSRUMAHComboBox.setItemText(0, QCoreApplication.translate("Form", u"kontrak", None))
        self.sTATUSRUMAHComboBox.setItemText(1, QCoreApplication.translate("Form", u"milik sendiri", None))

        self.kATEGORIIPMLabel.setText(QCoreApplication.translate("Form", u"KATEGORI IPM", None))
        self.kATEGORIIPMComboBox.setItemText(0, QCoreApplication.translate("Form", u"rendah", None))
        self.kATEGORIIPMComboBox.setItemText(1, QCoreApplication.translate("Form", u"menengah bawah", None))
        self.kATEGORIIPMComboBox.setItemText(2, QCoreApplication.translate("Form", u"menengah atas", None))
        self.kATEGORIIPMComboBox.setItemText(3, QCoreApplication.translate("Form", u"tinggi", None))

        self.dIBUATOLEHLabel.setText(QCoreApplication.translate("Form", u"DIBUAT OLEH", None))
        self.pushButton.setText(QCoreApplication.translate("Form", u"SIMPAN", None))
        self.pushButton_2.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        self.pushButton_3.setText(QCoreApplication.translate("Form", u"BERSIH", None))
        self.pushButton_4.setText(QCoreApplication.translate("Form", u"UBAH", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"id_kesejahteraan", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"id_keluarga", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"tahun", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"penghasilan", None));
        ___qtablewidgetitem4 = self.tableWidget.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"pendidikan_anak", None));
        ___qtablewidgetitem5 = self.tableWidget.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"status_rumah", None));
        ___qtablewidgetitem6 = self.tableWidget.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("Form", u"dibuat_oleh", None));
    # retranslateUi

