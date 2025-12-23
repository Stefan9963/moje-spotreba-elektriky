import streamlit as st
import pandas as pd

# Nastavení stránky
st.set_page_config(page_title="Škotnár Energie", page_icon="⚡")

# --- TVOJE CENY OD ČEZU ---
CENA_SILOVA = 2.8919  # s DPH
DIST_VT = 2.7432      # s DPH
DIST_NT = 0.2493      # s DPH
FIX_MESIC = 466       # Jistič + stálý plat + OTE
OSTATNI = 0.599       # OZE, daně, syst. služby

st.title("⚡ Moje Spotřeba - Škotnár")

# Inicializace paměti (aby se data nesmazala při každém kliknutí)
if 'historie' not in st.session_state:
    st.session_state.historie = []

# --- FORMULÁŘ PRO ZADÁNÍ ---
with st.container(border=True):
    st.subheader("Nové měření")
    col1, col2 = st.columns(2)
    with col1:
        mesic = st.selectbox("Měsíc", ["Leden", "Únor", "Březen", "Duben", "Květen", "Červen", "Červenec", "Srpen", "Září", "Říjen", "Listopad", "Prosinec"])
    with col2:
        rok = st.number_input("Rok", value=2025, step=1)
        
    vt = st.number_input("Vysoký tarif (kWh)", min_value=0, value=100)
    nt = st.number_input("Nízký tarif (kWh)", min_value=0, value=200)

    # Výpočet
    cena_celkem = (vt + nt) * CENA_SILOVA + (vt * DIST_VT) + (nt * DIST_NT) + (vt + nt) * OSTATNI + FIX_MESIC
    
    if st.button("Uložit do historie", type="primary"):
        zaznam = {
            "Období": f"{mesic} {rok}",
            "VT (kWh)": vt,
            "NT (kWh)": nt,
            "Celkem (Kč)": round(cena_celkem)
        }
        st.session_state.historie.append(zaznam)
        st.success("Uloženo!")

# --- ZOBRAZENÍ VÝSLEDKŮ ---
st.divider()
st.subheader(f"Aktuální odhad: {round(cena_celkem)} Kč")

if st.session_state.historie:
    df = pd.DataFrame(st.session_state.historie)
    
    # Graf vývoje ceny
    st.line_chart(df.set_index("Období")["Celkem (Kč)"])
    
    # Tabulka s historií
    st.dataframe(df, use_container_width=True)
    
    if st.button("Smazat historii"):
        st.session_state.historie = []
        st.rerun()
else:
    st.info("Zatím nemáš uložená žádná data. Zadej hodnoty a klikni na 'Uložit'.")

st.caption("Pamatuj na bonus 2 000 Kč od ČEZu!")
