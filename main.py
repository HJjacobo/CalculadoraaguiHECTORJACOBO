
from PyQt5 import QtWidgets

# para poder cargar la interfaz y se pueda cerrar
import sys

from load.load_menu_principal import MenuPricipal

def main():
    app = QtWidgets.QApplication(sys.argv)
    ventana = MenuPricipal()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()