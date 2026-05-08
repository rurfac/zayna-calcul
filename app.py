import streamlit as st

st.set_page_config(page_title="Zaynah Calcul", page_icon="💰")
st.title("💰 Calculateur Business")

montant = st.number_input("Montant de la transaction (f)", min_value=0, value=100000)

# Calculs
comm = montant * 0.075
frais_wave = 1000
total_frais = comm + frais_wave
reste = montant - total_frais

st.divider()
c1, c2 = st.columns(2)
with c1:
    st.metric("Commission (7.5%)", f"{comm:,.0f} f")
    st.metric("Frais Wave", f"{frais_wave} f")
with c2:
    st.error(f"TOTAL FRAIS: {total_frais:,.0f} f")
    st.success(f"RESTE: {reste:,.0f} f")