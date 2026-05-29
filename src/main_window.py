from tkinter import Button
from window import Ui_MainWindow
from PySide6.QtWidgets import QMainWindow, QApplication, QPushButton
from sys import argv
from utils import isValidNumber, isNumOrDot, \
    convertToNumber, stylestr
from math import pow
from PySide6.QtCore import QObject, QEvent, Qt, Signal


class MainWindow(QMainWindow, Ui_MainWindow):
    enterPressed = Signal(str)
    clearPressed = Signal()
    deletePressed = Signal()
    negativePressed = Signal(str)
    operatorPressed = Signal(str)
    numOrDotPressed = Signal(str)

    def __init__(self, /, parent=None):
        super().__init__(parent)
        self._left: str | None = None
        self._right: str | None = None
        self._op: str | None = None
        self.setupUi(self)
        self.adjustSize()
        self.setFixedSize(430, 550)
        self.display.clear()
        self.display.setProperty('class', 'display')
        self.display.installEventFilter(self)
        self.info.clear()
        self.info.setProperty('class', 'info')
        for i in range(11):
            button: QPushButton = getattr(self, f'numButton_{i}')
            button.clicked.connect(self.setTextToDisplay)
            button.setProperty('class', 'numOrDot')
        for i in range(9):
            opButton: QPushButton = getattr(self, f'opButton_{i}')
            opButton.clicked.connect(self.specialButtonClicked)
            opButton.setProperty('class', 'specialButton')
        
        self.enterPressed.connect(self.eqButtonClicked)
        self.clearPressed.connect(self._clean)
        self.deletePressed.connect(self._backspace)
        self.negativePressed.connect(self.numberToNegative)
        self.operatorPressed.connect(self.opButtonClicked)
        self.numOrDotPressed.connect(self.setTextToDisplay)

        self.setStyleSheet(stylestr)

    # def eventFilter(self, watched: QObject, event: QEvent):
    #     if event.type == QEvent.Type.KeyPress:
    #         print(event.type())
    #     return super().eventFilter(watched, event)

    def keyPressEvent(self, event: QEvent):
        text = event.text().strip().lower()
        key = event.key()
        KEYS = Qt.Key

        isEnter = key in [KEYS.Key_Enter, KEYS.Key_Return, KEYS.Key_Equal]
        isClear = key in [KEYS.Key_C, KEYS.Key_Escape]
        isDelete = key in [KEYS.Key_Backspace, KEYS.Key_Delete]
        isNegative = key in [KEYS.Key_N]
        isOperator = key in [KEYS.Key_P, KEYS.Key_Slash, KEYS.Key_Asterisk,
                             KEYS.Key_Minus, KEYS.Key_Plus]
        
        if isEnter:
            text = self.display.text()
            self.enterPressed.emit(text)
            return event.ignore()
    
        if isClear:
            self.clearPressed.emit()
            return event.ignore()
    
        if isDelete:
            self.deletePressed.emit()
            return event.ignore()
    
        if isNegative:
            text = self.display.text()
            self.negativePressed.emit(text)
            return event.ignore()
    
        if isOperator:
            if text == 'p':
                text = '^'
            self.operatorPressed.emit(text)
            return event.ignore()
    
        if isNumOrDot(text):
            self.numOrDotPressed.emit(text)
            return event.ignore()
    
    def connectButtonClicked(self, button: QPushButton, func):
        button.clicked.connect(func)

    def setTextToDisplay(self, emited):
        buttonClicked = self.sender()
        if not emited:
            buttonText = buttonClicked.text()
        else:
            buttonText = emited
        displayText = self.display.text() + buttonText
        
        if not isValidNumber(displayText) or not isNumOrDot(displayText):
            return
        
        self.display.setText(displayText)

    def specialButtonClicked(self):
        buttonClicked = self.sender()

        if buttonClicked:
            buttonText = buttonClicked.text()
            displayText = self.display.text()
            
            if buttonText.lower() in 'p/*-+':
                if buttonText.lower() == 'p':
                    buttonText = '^'

                self.opButtonClicked(buttonText.lower())

            if buttonText.lower() == 'c':
                self._clean()

            if buttonText.lower() == 'd':
                self._backspace()

            if buttonText.lower() == 'n':
                self.numberToNegative(displayText)

            if buttonText.lower() == '=':
                self.eqButtonClicked(displayText)
        
    def opButtonClicked(self, buttonText):
        displayText = self.display.text()
        if not isValidNumber(displayText) and self._left is None:
            return
            
        if self._left is None:
            self._left = convertToNumber(displayText)
        
        self._op = buttonText
        self.info.setText(f'{self._left} {self._op}')
        self.display.clear()

    def eqButtonClicked(self, displayText):
        if not isValidNumber(displayText) or self._op is None:
            return
            
        self._right = convertToNumber(displayText)
        self.display.clear()
        equation = f'{self._left} {self._op} {self._right}'
        self.info.setText(equation)

        try:
            result = eval(equation)
            if '^' in self._op:
                result = pow(self._left, self._right)
                self.display.setText(str(round(result, 2)))
                return
            result = convertToNumber(result)
            self.info.setText(f'{equation} = {result}')
            self.display.setText(str(result))
            self._left = convertToNumber(result)
            self._right = None
            self._op = None

        except (ZeroDivisionError, ValueError, OverflowError):
            self.display.setText('Error')
       
    def _clean(self):
        self._left = None
        self._right = None
        self._op = None
        self.display.clear()
        self.info.clear()
    
    def _backspace(self):
        displayText = self.display.text()
        textToDisplay = displayText[:-1]
        
        if len(textToDisplay) == 0:
            self._clean()

        if not isValidNumber(textToDisplay):
            return
        self.display.setText(textToDisplay)

    def numberToNegative(self, string):
        if not isValidNumber(string):
            return
        
        number = float(string)
        if number.is_integer():
            number = int(number)
        negativeNumber = number * -1
        self.display.setText(str(negativeNumber))

if __name__ == '__main__':
    app = QApplication(argv)
    window = MainWindow()
    window.show()
    app.exec()
