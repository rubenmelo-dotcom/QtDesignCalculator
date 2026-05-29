# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'window.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QLabel, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(435, 589)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayoutWidget = QWidget(self.centralwidget)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(0, 10, 433, 535))
        self.externGrid = QGridLayout(self.gridLayoutWidget)
        self.externGrid.setObjectName(u"externGrid")
        self.externGrid.setContentsMargins(0, 0, 0, 0)
        self.display = QLabel(self.gridLayoutWidget)
        self.display.setObjectName(u"display")
        self.display.setEnabled(True)
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.display.sizePolicy().hasHeightForWidth())
        self.display.setSizePolicy(sizePolicy1)
        self.display.setMinimumSize(QSize(350, 80))
        self.display.setMaximumSize(QSize(350, 80))
        font = QFont()
        font.setPointSize(40)
        self.display.setFont(font)
        self.display.setLayoutDirection(Qt.RightToLeft)
        self.display.setAlignment(Qt.AlignCenter)

        self.externGrid.addWidget(self.display, 2, 0, 1, 1)

        self.info = QLabel(self.gridLayoutWidget)
        self.info.setObjectName(u"info")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.info.sizePolicy().hasHeightForWidth())
        self.info.setSizePolicy(sizePolicy2)
        self.info.setMaximumSize(QSize(200, 24))
        font1 = QFont()
        font1.setPointSize(17)
        self.info.setFont(font1)
        self.info.setLayoutDirection(Qt.RightToLeft)
        self.info.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.externGrid.addWidget(self.info, 1, 0, 1, 1)

        self.buttonsGrid = QGridLayout()
        self.buttonsGrid.setObjectName(u"buttonsGrid")
        self.opButton_0 = QPushButton(self.gridLayoutWidget)
        self.opButton_0.setObjectName(u"opButton_0")
        self.opButton_0.setMinimumSize(QSize(70, 70))
        self.opButton_0.setMaximumSize(QSize(70, 70))
        font2 = QFont()
        font2.setPointSize(35)
        self.opButton_0.setFont(font2)

        self.buttonsGrid.addWidget(self.opButton_0, 0, 0, 1, 1)

        self.numButton_4 = QPushButton(self.gridLayoutWidget)
        self.numButton_4.setObjectName(u"numButton_4")
        self.numButton_4.setMinimumSize(QSize(70, 70))
        self.numButton_4.setMaximumSize(QSize(70, 70))
        self.numButton_4.setFont(font2)

        self.buttonsGrid.addWidget(self.numButton_4, 3, 0, 1, 1)

        self.numButton_1 = QPushButton(self.gridLayoutWidget)
        self.numButton_1.setObjectName(u"numButton_1")
        self.numButton_1.setMinimumSize(QSize(70, 70))
        self.numButton_1.setMaximumSize(QSize(70, 70))
        self.numButton_1.setFont(font2)

        self.buttonsGrid.addWidget(self.numButton_1, 4, 0, 1, 1)

        self.opButton_2 = QPushButton(self.gridLayoutWidget)
        self.opButton_2.setObjectName(u"opButton_2")
        self.opButton_2.setMinimumSize(QSize(70, 70))
        self.opButton_2.setMaximumSize(QSize(70, 70))
        self.opButton_2.setFont(font2)

        self.buttonsGrid.addWidget(self.opButton_2, 0, 2, 1, 1)

        self.opButton_1 = QPushButton(self.gridLayoutWidget)
        self.opButton_1.setObjectName(u"opButton_1")
        self.opButton_1.setMinimumSize(QSize(70, 70))
        self.opButton_1.setMaximumSize(QSize(70, 70))
        self.opButton_1.setFont(font2)

        self.buttonsGrid.addWidget(self.opButton_1, 0, 1, 1, 1)

        self.numButton_7 = QPushButton(self.gridLayoutWidget)
        self.numButton_7.setObjectName(u"numButton_7")
        self.numButton_7.setMinimumSize(QSize(70, 70))
        self.numButton_7.setMaximumSize(QSize(70, 70))
        self.numButton_7.setFont(font2)

        self.buttonsGrid.addWidget(self.numButton_7, 2, 0, 1, 1)

        self.opButton_3 = QPushButton(self.gridLayoutWidget)
        self.opButton_3.setObjectName(u"opButton_3")
        self.opButton_3.setMinimumSize(QSize(70, 70))
        self.opButton_3.setMaximumSize(QSize(70, 70))
        self.opButton_3.setFont(font2)

        self.buttonsGrid.addWidget(self.opButton_3, 0, 3, 1, 1)

        self.opButton_8 = QPushButton(self.gridLayoutWidget)
        self.opButton_8.setObjectName(u"opButton_8")
        self.opButton_8.setMinimumSize(QSize(70, 70))
        self.opButton_8.setMaximumSize(QSize(70, 70))
        self.opButton_8.setFont(font2)

        self.buttonsGrid.addWidget(self.opButton_8, 5, 0, 1, 1)

        self.numButton_8 = QPushButton(self.gridLayoutWidget)
        self.numButton_8.setObjectName(u"numButton_8")
        self.numButton_8.setMinimumSize(QSize(70, 70))
        self.numButton_8.setMaximumSize(QSize(70, 70))
        self.numButton_8.setFont(font2)

        self.buttonsGrid.addWidget(self.numButton_8, 2, 1, 1, 1)

        self.numButton_9 = QPushButton(self.gridLayoutWidget)
        self.numButton_9.setObjectName(u"numButton_9")
        self.numButton_9.setMinimumSize(QSize(70, 70))
        self.numButton_9.setMaximumSize(QSize(70, 70))
        self.numButton_9.setFont(font2)

        self.buttonsGrid.addWidget(self.numButton_9, 2, 2, 1, 1)

        self.opButton_4 = QPushButton(self.gridLayoutWidget)
        self.opButton_4.setObjectName(u"opButton_4")
        self.opButton_4.setMinimumSize(QSize(70, 70))
        self.opButton_4.setMaximumSize(QSize(70, 70))
        self.opButton_4.setFont(font2)

        self.buttonsGrid.addWidget(self.opButton_4, 2, 3, 1, 1)

        self.numButton_5 = QPushButton(self.gridLayoutWidget)
        self.numButton_5.setObjectName(u"numButton_5")
        self.numButton_5.setMinimumSize(QSize(70, 70))
        self.numButton_5.setMaximumSize(QSize(70, 70))
        self.numButton_5.setFont(font2)

        self.buttonsGrid.addWidget(self.numButton_5, 3, 1, 1, 1)

        self.numButton_6 = QPushButton(self.gridLayoutWidget)
        self.numButton_6.setObjectName(u"numButton_6")
        self.numButton_6.setMinimumSize(QSize(70, 70))
        self.numButton_6.setMaximumSize(QSize(70, 70))
        self.numButton_6.setFont(font2)

        self.buttonsGrid.addWidget(self.numButton_6, 3, 2, 1, 1)

        self.opButton_5 = QPushButton(self.gridLayoutWidget)
        self.opButton_5.setObjectName(u"opButton_5")
        self.opButton_5.setMinimumSize(QSize(70, 70))
        self.opButton_5.setMaximumSize(QSize(70, 70))
        self.opButton_5.setFont(font2)

        self.buttonsGrid.addWidget(self.opButton_5, 3, 3, 1, 1)

        self.numButton_2 = QPushButton(self.gridLayoutWidget)
        self.numButton_2.setObjectName(u"numButton_2")
        self.numButton_2.setMinimumSize(QSize(70, 70))
        self.numButton_2.setMaximumSize(QSize(70, 70))
        self.numButton_2.setFont(font2)

        self.buttonsGrid.addWidget(self.numButton_2, 4, 1, 1, 1)

        self.numButton_3 = QPushButton(self.gridLayoutWidget)
        self.numButton_3.setObjectName(u"numButton_3")
        self.numButton_3.setMinimumSize(QSize(70, 70))
        self.numButton_3.setMaximumSize(QSize(70, 70))
        self.numButton_3.setFont(font2)

        self.buttonsGrid.addWidget(self.numButton_3, 4, 2, 1, 1)

        self.opButton_6 = QPushButton(self.gridLayoutWidget)
        self.opButton_6.setObjectName(u"opButton_6")
        self.opButton_6.setMinimumSize(QSize(70, 70))
        self.opButton_6.setMaximumSize(QSize(70, 70))
        self.opButton_6.setFont(font2)

        self.buttonsGrid.addWidget(self.opButton_6, 4, 3, 1, 1)

        self.numButton_0 = QPushButton(self.gridLayoutWidget)
        self.numButton_0.setObjectName(u"numButton_0")
        self.numButton_0.setMinimumSize(QSize(70, 70))
        self.numButton_0.setMaximumSize(QSize(70, 70))
        self.numButton_0.setFont(font2)

        self.buttonsGrid.addWidget(self.numButton_0, 5, 1, 1, 1)

        self.numButton_10 = QPushButton(self.gridLayoutWidget)
        self.numButton_10.setObjectName(u"numButton_10")
        self.numButton_10.setMinimumSize(QSize(70, 70))
        self.numButton_10.setMaximumSize(QSize(70, 70))
        self.numButton_10.setFont(font2)

        self.buttonsGrid.addWidget(self.numButton_10, 5, 2, 1, 1)

        self.opButton_7 = QPushButton(self.gridLayoutWidget)
        self.opButton_7.setObjectName(u"opButton_7")
        self.opButton_7.setMinimumSize(QSize(70, 70))
        self.opButton_7.setMaximumSize(QSize(70, 70))
        self.opButton_7.setFont(font2)

        self.buttonsGrid.addWidget(self.opButton_7, 5, 3, 1, 1)


        self.externGrid.addLayout(self.buttonsGrid, 3, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 435, 21))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.display.setText(QCoreApplication.translate("MainWindow", u"Display", None))
        self.info.setText(QCoreApplication.translate("MainWindow", u"Info", None))
        self.opButton_0.setText(QCoreApplication.translate("MainWindow", u"C", None))
        self.numButton_4.setText(QCoreApplication.translate("MainWindow", u"4", None))
        self.numButton_1.setText(QCoreApplication.translate("MainWindow", u"1", None))
        self.opButton_2.setText(QCoreApplication.translate("MainWindow", u"P", None))
        self.opButton_1.setText(QCoreApplication.translate("MainWindow", u"D", None))
        self.numButton_7.setText(QCoreApplication.translate("MainWindow", u"7", None))
        self.opButton_3.setText(QCoreApplication.translate("MainWindow", u"/", None))
        self.opButton_8.setText(QCoreApplication.translate("MainWindow", u"N", None))
        self.numButton_8.setText(QCoreApplication.translate("MainWindow", u"8", None))
        self.numButton_9.setText(QCoreApplication.translate("MainWindow", u"9", None))
        self.opButton_4.setText(QCoreApplication.translate("MainWindow", u"*", None))
        self.numButton_5.setText(QCoreApplication.translate("MainWindow", u"5", None))
        self.numButton_6.setText(QCoreApplication.translate("MainWindow", u"6", None))
        self.opButton_5.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.numButton_2.setText(QCoreApplication.translate("MainWindow", u"2", None))
        self.numButton_3.setText(QCoreApplication.translate("MainWindow", u"3", None))
        self.opButton_6.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.numButton_0.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.numButton_10.setText(QCoreApplication.translate("MainWindow", u".", None))
        self.opButton_7.setText(QCoreApplication.translate("MainWindow", u"=", None))
    # retranslateUi

