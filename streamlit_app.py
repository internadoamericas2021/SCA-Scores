import streamlit as st
import datetime

# --- CONFIGURACIÓN DE LA APP ---
st.set_page_config(page_title="SCA-Scores", page_icon="🫀", layout="centered")

# --- ESTILO PERSONALIZADO (Branding) ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stButton>button { width: 100%; border-radius: 10px; height: 3em; background-color: #e63946; color: white; }
    .stProgress > div > div > div > div { background-color: #e63946; }
    </style>
    """, unsafe_allow_stdio=True)

# --- BASE DE DATOS TEMPORAL (Historial) ---
if 'historial' not in st.session_state:
    st.session_state.historial = []
if 'pantalla' not in st.session_state:
    st.session_state.pantalla = "menu"

# --- FUNCIONES DE NAVEGACIÓN ---
def ir_a(nombre_pantalla):
    st.session_state.pantalla = nombre_pantalla
    st.rerun()

# --- PANTALLA: MENÚ PRINCIPAL ---
if st.session_state.pantalla == "menu":
    st.title("🫀 SCA-Scores")
    st.subheader("Estratificación de Riesgo Coronario")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📏 TIMI Score"): ir_a("timi_select")
        if st.button("📈 GRACE Score"): ir_a("grace")
    with col2:
        if st.button("🧬 HEART Score"): ir_a("heart")
        if st.button("🫁 Killip & Kimball"): ir_a("kk")

    st.write("---")
    st.subheader("📋 Pacientes Evaluados")
    if not st.session_state.historial:
        st.info("No hay evaluaciones recientes.")
    else:
        for item in reversed(st.session_state.historial):
            st.text(f"🕒 {item['hora']} | {item['paciente']} | {item['escala']}: {item['puntos']} pts")

# --- PANTALLA: SELECCIÓN TIMI ---
elif st.session_state.pantalla == "timi_select":
    st.button("⬅️ Volver", on_click=lambda: ir_a("menu"))
    st.title("Selección de TIMI")
    st.write("¿Qué hallazgo presenta el ECG de ingreso?")
    if st.button("SCASEST (Sin elevación del ST)"):
        st.session_state.tipo_timi = "NSTEMI"
        ir_a("timi_run")
    if st.button("SCACEST (Con elevación del ST)"):
        st.session_state.tipo_timi = "STEMI"
        ir_a("timi_run")

# --- PANTALLA: KILLIP & KIMBALL (Visual) ---
elif st.session_state.pantalla == "kk":
    st.button("⬅️ Volver", on_click=lambda: ir_a("menu"))
    st.title("Clasificación Killip & Kimball")
    
    opciones = [
        {"clase": "I", "desc": "Sin signos de falla cardíaca.", "pts": 0, "img": "🫁 (Limpio)"},
        {"clase": "II", "desc": "Estertores basales, S3.", "pts": 20, "img": "💧 (Base)"},
        {"clase": "III", "desc": "Edema agudo de pulmón.", "pts": 39, "img": "🌊 (Lleno)"},
        {"clase": "IV", "desc": "Shock cardiogénico (PAS < 90).", "pts": 59, "img": "⚠️ (Shock)"}
    ]
    
    for opt in opciones:
        with st.container():
            col_img, col_txt = st.columns([1, 3])
            col_img.title(opt["img"])
            if col_txt.button(f"Clase {opt['clase']}: {opt['desc']}"):
                hora = datetime.datetime.now().strftime("%H:%M")
                st.session_state.historial.append({"hora": hora, "paciente": "Anónimo", "escala": "K&K", "puntos": opt["pts"]})
                ir_a("menu")

# --- (Nota: Aquí iría el resto de la lógica de TIMI, GRACE y HEART simplificada) ---
# Por brevedad, he puesto las estructuras clave.
