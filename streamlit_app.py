import streamlit as st
import datetime

st.set_page_config(page_title="SCA-Scores", page_icon="🫀")
st.markdown("<style>.stButton>button{width:100%;border-radius:10px;height:3.5em;background-color:#e63946;color:white;font-weight:bold;}</style>", unsafe_allow_html=True)

if 'h' not in st.session_state: st.session_state.h = []
if 'p' not in st.session_state: st.session_state.p = "menu"
if 'pts' not in st.session_state: st.session_state.pts, st.session_state.step = 0, 0

def nav(pantalla):
    st.session_state.p, st.session_state.pts, st.session_state.step = pantalla, 0, 0
    st.rerun()

def save(esc, pto, r=""):
    st.session_state.h.append({"t": datetime.datetime.now().strftime("%H:%M"), "e": esc, "p": pto, "r": r})
    nav("menu")

if st.session_state.p == "menu":
    st.title("🫀 SCA-Scores")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("📏 TIMI"): nav("t_sel")
        if st.button("🧬 HEART"): nav("heart")
    with c2:
        if st.button("📈 GRACE"): st.warning("Próximamente")
        if st.button("🫁 Killip"): nav("kk")
    st.write("---")
    st.subheader("📋 Historial")
    for i in reversed(st.session_state.h):
        st.write(f"🕒 {i['t']} - **{i['e']}**: {i['p']} pts {i['r']}")

elif st.session_state.p == "kk":
    if st.button("⬅️"): nav("menu")
    opts = [("I","Limpio",0,"🫁"),("II","S3/Estertores",20,"💧"),("III","EAP",39,"🌊"),("IV","Shock",59,"⚠️")]
    for cl, de, pt, ic in opts:
        if st.button(f"{ic} Clase {cl}: {de}"): save(f"Killip {cl}", pt)

elif st.session_state.p == "heart":
    if st.button("⬅️"): nav("menu")
    qs = [
        ("Historia", [("Leve",0),("Mod",1),("Alta",2)]),
        ("ECG", [("Normal",0),("Inesp",1),("ST dep",2)]),
        ("Edad", [("<45",0),("45-64",1),(">=65",2)]),
        ("Riesgo", [("0",0),("1-2",1),(">=3",2)]),
        ("Tropo", [("Normal",0),("1-3x",1),(">3x",2)])
    ]
    if st.session_state.step < len(qs):
        st.subheader(qs[st.session_state.step][0])
        for txt, v in qs[st.session_state.step][1]:
            if st.button(txt):
                st.session_state.pts += v
                st.session_state.step += 1
                st.rerun()
    else:
        res = "Bajo" if st.session_state.pts<=3 else "Intermedio" if st.session_state.pts<=6 else "Alto"
        st.success(f"HEART: {st.session_state.pts} ({res})")
        if st.button("Guardar"): save("HEART", st.session_state.pts, f"({res})")

elif st.session_state.p == "t_sel":
    if st.button("⬅️"): nav("menu")
    if st.button("SCASEST (NSTEMI)"): st.session_state.tipo="NSTEMI"; nav("t_run")
    if st.button("SCACEST (STEMI)"): st.session_state.tipo="STEMI"; nav("t_run")

elif st.session_state.p == "t_run":
    if st.button("⬅️"): nav("t_sel")
    txts = ["Edad >=65?","3+ Factores?","Estenosis >=50?","Cambios ST?","Angina >=2/24h?","AAS 7d?","Enzimas (+)?"]
    if st.session_state.step < len(txts):
        st.info(txts[st.session_state.step])
        if st.button("SÍ"): st.session_state.pts += 1; st.session_state.step += 1; st.rerun()
        if st.button("NO"): st.session_state.step += 1; st.rerun()
    else:
        st.success(f"TIMI {st.session_state.tipo}: {st.session_state.pts}")
        if st.button("Guardar"): save(f"TIMI {st.session_state.tipo}", st.session_state.pts)
