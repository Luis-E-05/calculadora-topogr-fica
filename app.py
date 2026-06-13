import sys
import math
from PyQt5.QtWidgets import QApplication
from clases import TopografiaApp

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ventana = TopografiaApp()
    ventana.show()
    sys.exit(app.exec_())