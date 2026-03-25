import streamlit as st
import pandas as pd
from datetime import datetime
import urllib.parse
import os
from PIL import Image

# 1. CONFIGURACIÓN Y DIRECTORIOS PROPIOS PARA ISABEL
st.set_page_config(page_title="Dra. Isabel Ramirez - Odontología", layout="wide", page_icon="🦷")

# Crear carpetas exclusivas para Isabel
carpetas_isabel = ["expedientes_isabel", "casos_clinicos_isabel"]
for carpeta in carpetas_isabel:
    if not os.path.exists(carpeta):
        os.makedirs(carpeta)

def guardar_dato(nuevo_registro, archivo):
    if os.path.exists(archivo):
        df = pd.read_excel(archivo)
        df = pd.concat([df, pd.DataFrame([nuevo_registro])], ignore_index=True)
    else:
        df = pd.DataFrame([nuevo_registro])
    df.to_excel(archivo, index=False)

# 2. ESTILO VISUAL PERSONALIZADO
st.markdown("""
    <style>
    .main { background-color: #fdfefe; }
    .stTabs [aria-selected="true"] { background-color: #6c5ce7; color: white; border-radius: 5px; }
    .wa-btn { background-color: #25D366; color: white; padding: 12px; text-align: center; border-radius: 8px; text-decoration: none; display: block; font-weight: bold; margin-top: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🦷 Sistema de Gestión Odontológica")
st.subheader("Dra. Isabel Ramirez")
st.sidebar.info(f"Gestionado por: Juan\nFecha: {datetime.now().strftime('%d/%m/%Y')}")

# PESTAÑAS
tab1, tab2, tab3, tab4 = st.tabs(["👥 Pacientes", "🦷 Odontograma y Casos", "📅 Citas/WhatsApp", "💰 Presupuesto"])

# --- TAB 1: REGISTRO DE PACIENTES ---
with tab1:
    col_reg, col_lista = st.columns([1, 1])
    with col_reg:
        st.subheader("📝 Registro de Paciente")
        with st.form("registro_isabel"):
            nombre = st.text_input("Nombre Completo")
            cedula = st.text_input("Cédula")
            tel = st.text_input("Teléfono (Ej: 58412...)")
            foto_perfil = st.file_uploader("Foto de Perfil", type=['jpg', 'png', 'jpeg'])
            if st.form_submit_button("Guardar Ficha"):
                if nombre and cedula:
                    guardar_dato({"Fecha": datetime.now(), "Nombre": nombre, "Cedula": cedula, "Tel": tel}, "pacientes_isabel.xlsx")
                    if foto_perfil:
                        with open(f"expedientes_isabel/{cedula}_perfil.jpg", "wb") as f:
                            f.write(foto_perfil.getbuffer())
                    st.success(f"✅ Paciente {nombre} registrado en el sistema de Isabel.")
                else:
                    st.error("Por favor, ingresa Nombre y Cédula.")

# --- TAB 2: ODONTOGRAMA Y CASOS CLÍNICOS ---
with tab2:
    st.subheader("🦷 Casos Clínicos - Dra. Isabel")
    st.info("Registro de hallazgos por pieza dental.")

    with st.container():
        c1, c2 = st.columns(2)
        with c1:
            paciente_id = st.text_input("Cédula del Paciente")
            num_pieza = st.number_input("Número de Pieza", 11, 85, value=11)
            estado_pieza = st.selectbox("Diagnóstico", ["Sano", "Caries", "Endodoncia", "Ausente", "Restauración"])
        
        with c2:
            notas_isabel = st.text_area("Observaciones del caso")
            archivo_clinico = st.file_uploader("Adjuntar Evidencia (Foto/PDF)", type=['jpg', 'png', 'pdf'])

        if st.button("Guardar Caso Clínico"):
            if paciente_id:
                datos_h = {"Fecha": datetime.now().strftime("%d/%m/%Y"), "Cedula": paciente_id, "Pieza": num_pieza, "Estado": estado_pieza, "Notas": notas_isabel}
                guardar_dato(datos_h, "historial_isabel.xlsx")
                
                if archivo_clinico:
                    extension = archivo_clinico.name.split('.')[-1]
                    nombre_f = f"{paciente_id}_pieza{num_pieza}_{datetime.now().strftime('%H%M%S')}.{extension}"
                    with open(f"casos_clinicos_isabel/{nombre_f}", "wb") as f:
                        f.write(archivo_clinico.getbuffer())
                    st.success(f"✅ Archivo guardado para Isabel: {nombre_f}")
                else:
                    st.success("✅ Registro guardado satisfactoriamente.")
            else:
                st.error("Indique la cédula del paciente.")

# --- TAB 3: CITAS Y WHATSAPP ---
with tab3:
    st.subheader("📅 Agenda Isabel Ramirez")
    ca, cb = st.columns(2)
    f_cita = ca.date_input("Fecha", min_value=datetime.now())
    h_cita = ca.time_input("Hora")
    p_cita = cb.text_input("Paciente")
    t_cita = cb.text_input("WhatsApp (58...)")
    
    mensaje = f"Hola {p_cita}, la Dra. Isabel Ramirez le recuerda su cita el {f_cita.strftime('%d/%m/%Y')} a las {h_cita.strftime('%I:%M %p')}. ¡Feliz día!"
    link_wa = f"https://wa.me/{t_cita}?text={urllib.parse.quote(mensaje)}"
    
    if st.button("Agendar y Generar Link"):
        guardar_dato({"Fecha": f_cita, "Hora": str(h_cita), "Paciente": p_cita, "Tel": t_cita}, "citas_isabel.xlsx")
        st.markdown(f'<a href="{link_wa}" target="_blank" class="wa-btn">📲 Enviar WhatsApp de Isabel</a>', unsafe_allow_html=True)

# --- TAB 4: PRESUPUESTO ---
with tab4:
    st.subheader("💰 Presupuestos Rápidos")
    precios = {"Limpieza": 30, "Restauración": 40, "Extracción": 50, "Endodoncia": 150, "Prótesis": 300}
    seleccion = st.multiselect("Servicios", list(precios.keys()))
    monto_total = sum([precios[s] for s in seleccion])
    st.write(f"### Total Presupuesto: ${monto_total}")