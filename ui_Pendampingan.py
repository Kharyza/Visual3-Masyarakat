# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Pendampingan.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFormLayout,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(495, 618)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(40, 20, 291, 241))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.nAMAPROGRAMLabel = QLabel(self.formLayoutWidget)
        self.nAMAPROGRAMLabel.setObjectName(u"nAMAPROGRAMLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.nAMAPROGRAMLabel)

        self.nAMAPROGRAMLineEdit = QLineEdit(self.formLayoutWidget)
        self.nAMAPROGRAMLineEdit.setObjectName(u"nAMAPROGRAMLineEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.nAMAPROGRAMLineEdit)

        self.tANGGALSELESAILabel = QLabel(self.formLayoutWidget)
        self.tANGGALSELESAILabel.setObjectName(u"tANGGALSELESAILabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.tANGGALSELESAILabel)

        self.tANGGALSELESAIDateEdit = QDateEdit(self.formLayoutWidget)
        self.tANGGALSELESAIDateEdit.setObjectName(u"tANGGALSELESAIDateEdit")
        self.tANGGALSELESAIDateEdit.setCalendarPopup(True)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.tANGGALSELESAIDateEdit)

        self.tANGGALSELESAILabel_2 = QLabel(self.formLayoutWidget)
        self.tANGGALSELESAILabel_2.setObjectName(u"tANGGALSELESAILabel_2")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.tANGGALSELESAILabel_2)

        self.tANGGALSELESAIDateEdit_2 = QDateEdit(self.formLayoutWidget)
        self.tANGGALSELESAIDateEdit_2.setObjectName(u"tANGGALSELESAIDateEdit_2")
        self.tANGGALSELESAIDateEdit_2.setCalendarPopup(True)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.tANGGALSELESAIDateEdit_2)

        self.lEMBAGAPENDAMPINGLabel = QLabel(self.formLayoutWidget)
        self.lEMBAGAPENDAMPINGLabel.setObjectName(u"lEMBAGAPENDAMPINGLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.lEMBAGAPENDAMPINGLabel)

        self.lEMBAGAPENDAMPINGLineEdit = QLineEdit(self.formLayoutWidget)
        self.lEMBAGAPENDAMPINGLineEdit.setObjectName(u"lEMBAGAPENDAMPINGLineEdit")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.lEMBAGAPENDAMPINGLineEdit)

        self.iDUSAHALabel = QLabel(self.formLayoutWidget)
        self.iDUSAHALabel.setObjectName(u"iDUSAHALabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.iDUSAHALabel)

        self.comboBox = QComboBox(self.formLayoutWidget)
        self.comboBox.setObjectName(u"comboBox")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.comboBox)

        self.dIBUATOLEHLabel = QLabel(self.formLayoutWidget)
        self.dIBUATOLEHLabel.setObjectName(u"dIBUATOLEHLabel")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.dIBUATOLEHLabel)

        self.comboBox_2 = QComboBox(self.formLayoutWidget)
        self.comboBox_2.setObjectName(u"comboBox_2")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.comboBox_2)


        self.verticalLayout.addWidget(self.formLayoutWidget)

        self.formLayoutWidget_2 = QWidget(Form)
        self.formLayoutWidget_2.setObjectName(u"formLayoutWidget_2")
        self.formLayoutWidget_2.setGeometry(QRect(100, 280, 171, 80))
        self.formLayout_2 = QHBoxLayout(self.formLayoutWidget_2)
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.formLayout_2.setContentsMargins(0, 0, 0, 0)
        self.pushButton = QPushButton(self.formLayoutWidget_2)
        self.pushButton.setObjectName(u"pushButton")

        self.formLayout_2.addWidget(self.pushButton)

        self.pushButton_2 = QPushButton(self.formLayoutWidget_2)
        self.pushButton_2.setObjectName(u"pushButton_2")

        self.formLayout_2.addWidget(self.pushButton_2)

        self.pushButton_3 = QPushButton(self.formLayoutWidget_2)
        self.pushButton_3.setObjectName(u"pushButton_3")

        self.formLayout_2.addWidget(self.pushButton_3)

        self.pushButton_4 = QPushButton(self.formLayoutWidget_2)
        self.pushButton_4.setObjectName(u"pushButton_4")

        self.formLayout_2.addWidget(self.pushButton_4)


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
        self.tableWidget.setGeometry(QRect(50, 370, 256, 192))

        self.verticalLayout.addWidget(self.tableWidget)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.nAMAPROGRAMLabel.setText(QCoreApplication.translate("Form", u"NAMA PROGRAM", None))
        self.tANGGALSELESAILabel.setText(QCoreApplication.translate("Form", u"TANGGAL MULAI", None))
        self.tANGGALSELESAILabel_2.setText(QCoreApplication.translate("Form", u"TANGGAL SELESAI", None))
        self.lEMBAGAPENDAMPINGLabel.setText(QCoreApplication.translate("Form", u"LEMBAGA PENDAMPING", None))
        self.iDUSAHALabel.setText(QCoreApplication.translate("Form", u"ID USAHA", None))
        self.dIBUATOLEHLabel.setText(QCoreApplication.translate("Form", u"DIBUAT OLEH", None))
        self.pushButton.setText(QCoreApplication.translate("Form", u"SIMPAN", None))
        self.pushButton_2.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        self.pushButton_3.setText(QCoreApplication.translate("Form", u"BERSIH ", None))
        self.pushButton_4.setText(QCoreApplication.translate("Form", u"UBAH", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"id_pendampingan", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"New Column", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"nama_program", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"tanggal_mulai", None));
        ___qtablewidgetitem4 = self.tableWidget.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"tanggal_selesai", None));
        ___qtablewidgetitem5 = self.tableWidget.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"id_usaha", None));
        ___qtablewidgetitem6 = self.tableWidget.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("Form", u"dibuat_oleh", None));
    # retranslateUi

