# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'serial.ui'
##
## Created by: Qt User Interface Compiler version 6.11.0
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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QPushButton,
    QSizePolicy, QSlider, QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(611, 513)
        font = QFont()
        font.setPointSize(18)
        Dialog.setFont(font)
        self.verticalLayoutWidget = QWidget(Dialog)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(20, 50, 160, 221))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.verticalLayoutWidget)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout.addWidget(self.label_2)

        self.label = QLabel(self.verticalLayoutWidget)
        self.label.setObjectName(u"label")

        self.verticalLayout.addWidget(self.label)

        self.horizontalSlider = QSlider(Dialog)
        self.horizontalSlider.setObjectName(u"horizontalSlider")
        self.horizontalSlider.setGeometry(QRect(210, 220, 341, 16))
        self.horizontalSlider.setOrientation(Qt.Orientation.Horizontal)
        self.btn_on = QPushButton(Dialog)
        self.btn_on.setObjectName(u"btn_on")
        self.btn_on.setGeometry(QRect(220, 110, 83, 26))
        self.btn_off = QPushButton(Dialog)
        self.btn_off.setObjectName(u"btn_off")
        self.btn_off.setGeometry(QRect(350, 110, 83, 26))
        self.btn_rev = QPushButton(Dialog)
        self.btn_rev.setObjectName(u"btn_rev")
        self.btn_rev.setGeometry(QRect(470, 110, 83, 26))
        self.label_3 = QLabel(Dialog)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(250, 80, 21, 21))
        self.label_4 = QLabel(Dialog)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(370, 80, 54, 21))
        self.label_5 = QLabel(Dialog)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(480, 75, 54, 21))

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"\u706f\u7684\u4eae\u706d", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"\u706f\u7684\u4eae\u5ea6", None))
        self.btn_on.setText(QCoreApplication.translate("Dialog", u"PushButton", None))
        self.btn_off.setText(QCoreApplication.translate("Dialog", u"PushButton", None))
        self.btn_rev.setText(QCoreApplication.translate("Dialog", u"PushButton", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"\u5f00", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"\u5173", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"\u7ffb\u8f6c", None))
    # retranslateUi

