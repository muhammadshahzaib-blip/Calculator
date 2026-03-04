import streamlit as st

st.set_page_config(page_title="Keyboard Calculator")

st.title("🔢 Simple Calculator")

# 1. Initialize session state
if "expression" not in st.session_state:
    st.session_state.expression = ""

# 2. Function to convert symbols
def convert_symbols(expression):
    return (
        expression.replace("➕", "+")
        .replace("➖", "-")
        .replace("✖", "*")
        .replace("➗", "/")
    )

# 3. Logic to update calculator
def update_calc(char):
    if char == "Clear":
        st.session_state.expression = ""

    elif char == "Back":
        st.session_state.expression = st.session_state.expression[:-1]

    elif char == "=":
        try:
            exp = convert_symbols(st.session_state.expression)
            result = eval(exp)
            st.session_state.expression = str(result)
        except Exception:
            st.session_state.expression = "Error"

    else:
        if st.session_state.expression == "Error":
            st.session_state.expression = ""
        st.session_state.expression += str(char)

# 4. Display screen
st.text_input(
    "Result",
    value=st.session_state.expression,
    disabled=True,
    label_visibility="hidden"
)

# 5. Buttons layout
buttons = [
    ["7", "8", "9", "➗"],
    ["4", "5", "6", "✖"],
    ["1", "2", "3", "➖"],
    ["0", ".", "=", "➕"],
    ["Clear", "Back"]
]

for r, row in enumerate(buttons):
    cols = st.columns(len(row))
    for c, char in enumerate(row):
        if cols[c].button(char, key=f"btn_{r}_{c}", use_container_width=True):
            update_calc(char)
            st.rerun()