# File: propositional_logic_app.py
import streamlit as st
from sympy.logic.boolalg import And, Or, Not, Implies, Equivalent
from sympy import symbols
from sympy.logic.boolalg import truth_table

st.title("Propositional Logic Simulator (MVP)")

# Step 1: Get user input for variables and expression
variables = st.text_input("Enter variables separated by commas (e.g., P,Q,R):", "P,Q")
expr_input = st.text_input("Enter logical expression (e.g., P & (Q | R)):", "P & (Q | R)")

var_list = [symbols(v.strip()) for v in variables.split(",")]

try:
    # Step 2: Convert string input to sympy expression
    expr = eval(expr_input, {v.name:v for v in var_list}, {"And":And, "Or":Or, "Not":Not, "Implies":Implies, "Equivalent":Equivalent})
    
    # Step 3: Display truth table
    st.subheader("Truth Table")
    tt = truth_table(expr, var_list)
    for row in tt:
        st.write(row)
    
except Exception as e:
    st.error(f"Error in expression: {e}")
