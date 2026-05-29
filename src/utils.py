import re

NUM_OR_DOT_REGEX = re.compile(r'^[0-9.]+$')


def isNumOrDot(string):
    return bool(NUM_OR_DOT_REGEX.search(string))


def isValidNumber(string):
    valid = False
    try:
        float(string)
        valid = True
    except ValueError:
        ...
    return valid


def convertToNumber(string):
    number = float(string)
    if number.is_integer():
        number = int(number)
    return round(number, 2)


stylestr = """
            QMainWindow {
                background-color: #2b2b2b;
            }
            
            QLabel[class="display"] {
                background-color: #708090;
                color: #ffffff;
                border: 2px solid #3f3f3f;
                border-radius: 8px;
                padding: 10px;
                font-size: 50px;
            }
            
            QLabel[class="info"] {
                background-color: white;
                color: black;
                border-radius: 3px;
                font-size: 22px;
            }
            
            QPushButton[class="numOrDot"] {
                background-color: black;
                color: #FA8072;
                border: none;
                border-radius: 5px;
                font-size: 50px;
                min-height: 40px;
            }
            
            QPushButton[class="specialButton"] {
                background-color: #1E90FF;
                color:white;
                border: none;
                border-radius: 5px;
                font-size: 50px;
                min-height: 40px;
            }
            
            QPushButton:hover {
                background-color: #4b4e50;
            }
            
            QPushButton:pressed {
                background-color: #2b2b2b;
            }
        """