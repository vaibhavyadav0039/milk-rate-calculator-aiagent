import io
import json
import os
import matplotlib.pyplot as plt
import streamlit as st
from dotenv import load_dotenv

from crew.workflow import run_workflow

# Load environment variables
load_dotenv()


# Check if API key is available
if not os.getenv("GROQ_API_KEY"):
    st.error("⚠️ GROQ_API_KEY not found. Please add it to your .env file.")
    st.stop()

st.set_page_config(page_title="Milk Quality Check AI Agent", layout="wide")

st.title("Milk Quality Check AI Agent")
st.markdown("A lightweight, free-rule-based multi-agent system that evaluates milk samples and suggests grade & price.")

with st.form("input_form"):
    st.header("Sample Inputs")
    col1, col2 = st.columns(2)
    with col1:
        fat = st.number_input("Fat (%)", min_value=0.0, max_value=20.0, value=3.5, step=0.1, format="%.2f")
        snf = st.number_input("SNF (%)", min_value=0.0, max_value=20.0, value=8.5, step=0.1, format="%.2f")
    with col2:
        farmer_no = st.text_input("Farmer Number", value="F001")

    run = st.form_submit_button("Run Analysis")

if run:
    inputs = {
        "farmer_no": farmer_no,
        "fat": float(fat),
        "snf": float(snf),
    }

    result = run_workflow(inputs)
    st.session_state.result = result
    st.session_state.inputs = inputs

if 'result' in st.session_state:
    result = st.session_state.result
    inputs = st.session_state.inputs

    # Display results
    st.subheader("Result")
    
    # Prominent price display
    st.success(f"🥛 **PRICE PER LITER: ₹{result.get('price_per_liter',0):.2f}**")
    
    left, right = st.columns([2, 1])
    with left:
        st.markdown(f"**Farmer No:** {result.get('farmer_no','-')}")
        st.markdown(f"**Grade:** {result.get('grade','-')}")
        st.markdown("**Remarks:**")
        for r in result.get("remarks", []):
            st.write(f"- {r}")

    with right:
        st.metric("Quality Score", f"{result.get('quality_score',0):.1f}/100")
        st.metric("Fat (%)", f"{inputs['fat']:.2f}%")
        st.metric("SNF (%)", f"{inputs['snf']:.2f}%")

    # Total Price Calculator
    st.markdown("---")
    st.subheader("💰 Total Price Calculator")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        milk_amount = st.number_input("Milk Amount (Liters)", min_value=0.0, value=100.0, step=1.0, key="milk_calc")
    with col2:
        rate_per_liter = result.get('price_per_liter', 0)
        st.metric("Rate per Liter", f"₹{rate_per_liter:.2f}")
    with col3:
        total_price = milk_amount * rate_per_liter
        st.success(f"**Total Price: ₹{total_price:.2f}**")
    


    # PDF download
    if st.button("Download PDF Report"):
        from fpdf import FPDF

        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, "Milk Quality Check Report", ln=True)
        pdf.set_font("Arial", size=11)
        pdf.ln(4)
        pdf.multi_cell(0, 7, json.dumps(result, indent=2))
        pdf_bytes = pdf.output(dest='S').encode('latin-1')
        st.download_button(label="Download PDF", data=pdf_bytes, file_name=f"milk_report_{farmer_no}.pdf", mime="application/pdf")
