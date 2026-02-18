import streamlit as st
import datetime

# --- CONFIGURACIÓN DE LA APP ---
st.set_page_config(page_title="SCA-Scores", page_icon="🫀", layout="centered")

# --- ESTILO PERSONALIZADO ---
st.markdown("""
    <style>
    .stButton>button { width: 100%; border-radius: 10px; height: 3.5em; background-color: #e63946; color: white; font-weight: bold; border: none; }
    .stButton>button:hover { background-color: #ba2d3a; color: white; }
    .main { background-color: #0e1117; }
    </style>
    """, unsafe_allow_html=True) # <-- Aquí estaba el error corregido

# --- INICIALIZACIÓN DE VARIABLES (Memoria de la app) ---
if 'historial' not in st.session_state:
    st.session_state.historial = []
if 'pantalla' not in st.session_state:
    st.session_state.pantalla = "menu"
if 'puntos' not in st.session_state:
    st.session_state.puntos = 0
if 'paso' not in st.session_state:
    st.session_state.paso = 0

# --- FUNCIONES ---
def ir_a(nombre_pantalla):
    st.session_state.pantalla = nombre_pantalla
    st.session_state.puntos = 0
    st.session_state.paso = 0
    st.rerun()

def guardar_y_volver(nombre_escala, puntos_finales):
    hora = datetime.datetime.now().strftime("%H:%M")
    st.session_state.historial.append({
        "hora": hora, 
        "paciente": "Paciente Ref.", 
        "escala": nombre_escala, 
        "puntos": puntos_finales
    })
    ir_a("menu")

# --- PANTALLA: MENÚ PRINCIPAL ---
if st.session_state.pantalla == "menu":
    st.title("🫀 SCA-Scores")
    st.subheader("Estratificación de Riesgo")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📏 TIMI Score"): ir_a("timi_select")
        if st.button("📈 GRACE Score"): st.info("Módulo GRACE en desarrollo...")
    with col2:
        if st.button("🧬 HEART Score"): ir_a("heart")
        if st.button("🫁 Killip & Kimball"): ir_a("kk")

    st.write("---")
    st.subheader("📋 Pacientes Evaluados")
    if not st.session_state.historial:
        st.caption("No hay evaluaciones recientes.")
    else:
        for item in reversed(st.session_state.historial):
            st.write(f"🕒 **{item['hora']}** | {item['escala']}: `{item['puntos']} pts`")

# --- PANTALLA: KILLIP & KIMBALL (Visual) ---
elif st.session_state.pantalla == "kk":
    if st.button("⬅️ Volver"): ir_a("menu")
    st.title("Clasificación Killip & Kimball")
    st.write("Seleccione el estado clínico del paciente:")
    
    # Tarjetas Visuales
    opciones = [
        ("I", "Sin signos de falla cardíaca.", 0, "🫁"),
        ("II", "Estertores basales, S3.", 20, "💧"),
        ("III", "Edema agudo de pulmón.", 39, "🌊"),
        ("IV", "Shock cardiogénico (PAS < 90).", 59, "⚠️")
    ]
    
    for clase, desc, pts, icono in opciones:
        if st.button(f"{icono} Clase {clase}: {desc}"):
            guardar_y_volver(f"Killip {clase}", pts)

# --- PANTALLA: SELECCIÓN TIMI ---
elif st.session_state.pantalla == "timi_select":
    if st.button("⬅️ Volver"): ir_a("menu")
    st.title("Selección de Escala TIMI")
    st.write("¿Cómo está el segmento ST en el ECG?")
    if st.button("SCASEST (Sin Elevación del ST)"):
        st.session_state.tipo_timi = "NSTEMI"
        st.session_state.pantalla = "timi_run"
        st.rerun()
    if st.button("SCACEST (Con Elevación del ST)"):
        st.session_state.tipo_timi = "STEMI"
        st.session_state.pantalla = "timi_run"
        st.rerun()

# --- LÓGICA DE PREGUNTAS (Para TIMI y HEART) ---
elif st.session_state.pantalla == "timi_run":
    preguntas_nstemi = [
        "¿Edad ≥ 65 años?", "¿≥ 3 Factores de Riesgo Coronario?", 
        "¿Estenosis coronaria conocida ≥ 50%?", "¿Cambios en el ST ≥ 0.5mm?",
        "¿≥ 2 episodios de angina en 24h?", "¿Uso de AAS en últimos 7 días?",
        "¿Marcadores cardíacos elevados?"
    ]
    
    if st.session_state.paso < len(preguntas_nstemi):
        st.subheader(f"Paso {st.session_state.paso + 1} de {len(preguntas_nstemi)}")
        st.info(preguntas_nstemi[st.session_state.paso])
        col_si, col_no = st.columns(2)
        if col_si.button("SÍ"):
            st.session_state.puntos += 1
            st.session_state.paso += 1
            st.rerun()
        if col_no.button("NO"):
            st.session_state.paso += 1
            st.rerun()
    else:
        st.success(f"Puntaje Total: {st.session_state.puntos} puntos")
        if st.button("Guardar y Finalizar"):
            guardar_y_volver(f"TIMI {st.session_state.tipo_timi}", st.session_state.puntos)
