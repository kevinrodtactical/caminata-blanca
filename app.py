import streamlit as st
import pandas as pd
from datetime import datetime

# --- CONFIGURACIÓN E INTERFAZ ---
st.set_page_config(page_title="OPS: CAMINATA BLANCA V2.0", page_icon="🛡️", layout="centered")

# --- ESTILOS VISUALES TÁCTICOS ---
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stMetric { background-color: #ffffff; padding: 10px; border-radius: 10px; box-shadow: 2px 2px 5px rgba(0,0,0,0.1); }
    .wsp-btn { 
        display: block; width: 100%; padding: 15px; 
        background-color: #25D366; color: white; 
        text-align: center; border-radius: 8px; 
        text-decoration: none; font-weight: bold; font-size: 18px;
        margin-top: 10px; margin-bottom: 20px;
    }
    .call-btn { 
        display: block; width: 100%; padding: 12px; 
        background-color: #007bff; color: white; 
        text-align: center; border-radius: 8px; 
        text-decoration: none; margin-bottom: 10px;
        font-weight: bold;
    }
    .danger-zone { 
        background-color: #ff4b4b; color: white; 
        padding: 15px; border-radius: 10px; 
        border-left: 10px solid #8B0000;
    }
    .sos-blink { 
        background-color: #ff0000; color: white; 
        padding: 30px; text-align: center; 
        border-radius: 15px; font-weight: bold; font-size: 30px; 
        animation: blinker 0.8s linear infinite; 
    }
    @keyframes blinker { 50% { opacity: 0.2; } }
    </style>
""", unsafe_allow_html=True)

# --- BASE DE DATOS TEMPORAL (BITÁCORA) ---
if 'log' not in st.session_state:
    st.session_state['log'] = []

# --- VARIABLES DE ENTORNO ---
LINK_GRUPO = "https://chat.whatsapp.com/D40mfH1s3DyAiTGEs8ykL1"
FECHA_OP = "01-FEB-2026"
HORA_H = "09:00"

# --- MENÚ DE NAVEGACIÓN ---
menu = st.sidebar.radio("CENTRO DE MANDO:", 
    ["1. ESTADO ACTUAL", "2. COMUNICACIONES", "3. EVACUACIÓN (CÓDIGO ROJO)", "4. BITÁCORA", "5. SEÑAL SOS"])

# --- 1. ESTADO ACTUAL ---
if menu == "1. ESTADO ACTUAL":
    st.title("🛡️ OPS: CAMINATA BLANCA")
    st.subheader(f"📅 Fecha: {FECHA_OP} | Inicio: {HORA_H} hrs")
    
    c1, c2 = st.columns(2)
    c1.metric("TEMP", "27°C", "Humedad 63%")
    c2.metric("AVANCE", "3.8 KM", "Tiempo: 1h 15m")
    
    st.divider()
    zona = st.select_slider("PROGRESO EN RUTA:", 
        options=["INICIO", "ZONA A (J.Prado)", "ZONA B (Risso)", "ZONA C (Canevaro)", "ZONA D (Llegada)"])
    
    if zona == "ZONA B (Risso)":
        st.markdown('<div class="danger-zone">⚠️ ALERTA: ALTA DENSIDAD. Activar S-2 y S-3 en flancos. Atentos a infiltrados.</div>', unsafe_allow_html=True)
    
    st.info("💡 RECUERDE: Hidratación obligatoria en Km 1.5 y 3.0 (Uso de lentes de sol).")

# --- 2. COMUNICACIONES ---
elif menu == "2. COMUNICACIONES":
    st.title("📲 COMUNICACIONES")
    
    st.markdown(f'<a class="wsp-btn" href="{LINK_GRUPO}" target="_blank">💬 ABRIR GRUPO WHATSAPP</a>', unsafe_allow_html=True)
    
    st.subheader("📋 REPORTE RÁPIDO")
    col_a, col_b = st.columns(2)
    with col_a:
        loc = st.selectbox("UBICACIÓN", ["Arequipa/J.Prado", "Arequipa/Risso", "Arequipa/Canevaro", "Pque. Cervantes"])
    with col_b:
        status = st.selectbox("ESTATUS", ["🟢 TODO DESPEJADO", "🟡 SOSPECHOSO", "🟠 BLOQUEO RUTA", "🔴 ACCIDENTE"])
    
    msg = f"REPORTE {datetime.now().strftime('%H:%M')} | {loc} | {status}"
    st.code(msg, language="text")
    st.caption("Copia el texto arriba y pégalo en el grupo de WhatsApp.")
    
    st.divider()
    st.subheader("📞 LLAMADAS DIRECTAS")
    st.markdown('<a class="call-btn" href="tel:+51999999999">📞 LLAMAR A SOMBRA (CONDUCCIÓN)</a>', unsafe_allow_html=True)
    st.markdown('<a class="call-btn" href="tel:105" style="background-color:red;">🚓 EMERGENCIA PNP (105)</a>', unsafe_allow_html=True)

# --- 3. EVACUACIÓN ---
elif menu == "3. EVACUACIÓN (CÓDIGO ROJO)":
    st.title("🚨 PLAN DE EVACUACIÓN")
    st.error("Ruta Crítica de Extracción hacia Av. Petit Thouars")
    
    punto = st.selectbox("UBICACIÓN DEL INCIDENTE:", 
        ["Seleccione...", "Cruce Risso (Cdra 15-20)", "Cruce Canevaro (Cdra 10-14)", "Tramo Final (Cdra 4-9)"])
    
    if "Risso" in punto:
        st.markdown("### 🏃 ESCAPE: Jr. Bernardo Alcedo / Av. Tomás Guido")
    elif "Canevaro" in punto:
        st.markdown("### 🏃 ESCAPE: Jr. Manuel Segura")
    elif "Final" in punto:
        st.markdown("### 🏃 ESCAPE: Av. Cuba / Jr. Saco Oliveros")
        
    st.warning("EL VEHÍCULO SOMBRA ESPERA EN LA PARALELA (PETIT THOUARS).")

# --- 4. BITÁCORA ---
elif menu == "4. BITÁCORA":
    st.title("📝 BITÁCORA DE INCIDENTES")
    with st.form("log_form", clear_on_submit=True):
        t = st.text_input("Descripción del suceso:")
        btn = st.form_submit_button("REGISTRAR")
        if btn:
            entry = f"{datetime.now().strftime('%H:%M:%S')} - {t}"
            st.session_state['log'].append(entry)
            
    st.subheader("Historial Operativo:")
    for item in reversed(st.session_state['log']):
        st.write(item)

# --- 5. SEÑAL SOS ---
elif menu == "5. SEÑAL SOS":
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown('<div class="sos-blink">CÓDIGO ROJO<br>EXTRACCIÓN INMEDIATA</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    st.write("### INSTRUCCIONES:")
    st.write("1. Oriente la pantalla del teléfono hacia la Av. Petit Thouars.")
    st.write("2. Mantenga el dispositivo en alto.")
    st.write("3. La unidad 'Sombra' identificará el destello rojo.")