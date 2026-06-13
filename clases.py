from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, 
                             QPushButton, QVBoxLayout, QHBoxLayout, 
                             QTabWidget, QMessageBox, QGroupBox)
from PyQt5.QtCore import Qt
from funciones import (trRecPl, trPolRe, decimal_a_gms)



class TopografiaApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle('Calculadora Topográfica: Polar <-> Rectangular')
        self.resize(450, 350)
        
        # Crear el contenedor de pestañas (Tabs)
        tab_control = QTabWidget()
        tab_control.addTab(self.crear_pestana_polar_a_rect(), "Polar a Rectangular")
        tab_control.addTab(self.crear_pestana_rect_a_polar(), "Rectangular a Polar")
        
        # Layout principal
        layout_principal = QVBoxLayout()
        layout_principal.addWidget(tab_control)
        self.setLayout(layout_principal)

    def crear_pestana_polar_a_rect(self):
        pestaña = QWidget()
        layout = QVBoxLayout()
        
        # Entradas
        lbl_angulo = QLabel("Ángulo / Azimut (Grados decimales):")
        self.txt_angulo = QLineEdit()
        lbl_distancia1 = QLabel("Distancia (m):")
        self.txt_distancia1 = QLineEdit()
        
        # Botón
        btn_calcular1 = QPushButton("Calcular Coordenadas (N, E)")
        btn_calcular1.setStyleSheet("background-color: #3498db; color: white; font-weight: bold; padding: 6px;")
        btn_calcular1.clicked.connect(self.procesar_polar_a_rect)
        
        # Resultados
        grupo_resultados = QGroupBox("Resultados")
        layout_res = QVBoxLayout()
        self.lbl_res_norte = QLabel("Proyección Norte (N): -")
        self.lbl_res_este = QLabel("Proyección Este (E): -")
        layout_res.addWidget(self.lbl_res_norte)
        layout_res.addWidget(self.lbl_res_este)
        grupo_resultados.setLayout(layout_res)
        
        # Organizar Layout
        layout.addWidget(lbl_angulo)
        layout.addWidget(self.txt_angulo)
        layout.addWidget(lbl_distancia1)
        layout.addWidget(self.txt_distancia1)
        layout.addWidget(btn_calcular1)
        layout.addWidget(grupo_resultados)
        layout.addStretch()
        
        pestaña.setLayout(layout)
        return pestaña

    def crear_pestana_rect_a_polar(self):
        pestaña = QWidget()
        layout = QVBoxLayout()
        
        # Entradas
        lbl_norte = QLabel("Coordenada Norte (N):")
        self.txt_norte = QLineEdit()
        lbl_este = QLabel("Coordenada Este (E):")
        self.txt_este = QLineEdit()
        
        # Botón
        btn_calcular2 = QPushButton("Calcular Polar (Ángulo, Distancia)")
        btn_calcular2.setStyleSheet("background-color: #2ecc71; color: white; font-weight: bold; padding: 6px;")
        btn_calcular2.clicked.connect(self.procesar_rect_a_polar)
        
        # Resultados
        grupo_resultados = QGroupBox("Resultados")
        layout_res = QVBoxLayout()
        self.lbl_res_angulo = QLabel("Ángulo (GMS): -")
        self.lbl_res_distancia = QLabel("Distancia: -")
        layout_res.addWidget(self.lbl_res_angulo)
        layout_res.addWidget(self.lbl_res_distancia)
        grupo_resultados.setLayout(layout_res)
        
        
        layout.addWidget(lbl_norte)
        layout.addWidget(self.txt_norte)
        layout.addWidget(lbl_este)
        layout.addWidget(self.txt_este)
        layout.addWidget(btn_calcular2)
        layout.addWidget(grupo_resultados)
        layout.addStretch()
        
        pestaña.setLayout(layout)
        return pestaña

    # --- ACCIONES DE LOS BOTONES ---

    def procesar_polar_a_rect(self):
        try:
            angulo = float(self.txt_angulo.text())
            distancia = float(self.txt_distancia1.text())
            
            norte, este = trPolRe(angulo, distancia)
            
            self.lbl_res_norte.setText(f"Proyección Norte (N): {norte:.3f}")
            self.lbl_res_este.setText(f"Proyección Este (E): {este:.3f}")
        except ValueError:
            QMessageBox.warning(self, "Error de datos", "Por favor, introduce valores numéricos válidos.")

    def procesar_rect_a_polar(self):
        try:
            norte = float(self.txt_norte.text())
            este = float(self.txt_este.text())
            
            if norte == 0 and este == 0:
                QMessageBox.warning(self, "Error", "Norte y Este no pueden ser cero al mismo tiempo.")
                return
                
            angulo_gms, distancia = trRecPl(norte, este)
            
            self.lbl_res_angulo.setText(f"Ángulo (GMS): {angulo_gms}")
            self.lbl_res_distancia.setText(f"Distancia: {distancia:.3f}")
        except ValueError:
            QMessageBox.warning(self, "Error de datos", "Por favor, introduce valores numéricos válidos.")
