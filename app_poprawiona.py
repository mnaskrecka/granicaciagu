
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt

# --- Ustawienia strony -------------------------------------------------
st.set_page_config(
    page_title="Granica ciągu – wizualizacja ε–N",
    layout="wide"
)

st.title("Granica ciągu liczbowego – interaktywna wizualizacja definicji ε–N")

st.markdown("""
Aplikacja ma pomóc **intuicyjnie zrozumieć definicję granicy ciągu**:

limₙ→∞ aₙ = g  

oznacza, że:

dla każdego ε > 0 istnieje takie n₀, że dla wszystkich n > n₀ zachodzi  
|aₙ − g| < ε.

- Dla ciągów **zbieżnych** rysujemy **pas ε wokół granicy** i zaznaczamy, które wyrazy ciągu do niego wpadają.
- Dla ciągów **rozbieżnych / oscylujących bez granicy** pokazujemy tylko wykres, z komentarzem, czemu pas ε nie ma sensu w sensie definicji granicy.
""")

# --- Definicje ciągów --------------------------------------------------

def seq_one_over_n(n):
    return 1.0 / n

def seq_n_minus_1_over_n(n):
    return (n - 1) / n

def seq_alt_over_n(n):
    return (-1) ** n / n

def seq_geom_half(n):
    return (1/2.0) ** n

def seq_one_plus_one_over_n_pow_n(n):
    return (1 + 1.0 / n) ** n

def seq_n(n):
    return n

def seq_n2(n):
    return n**2

def seq_minus_one_pow_n(n):
    return (-1) ** n

def seq_sin_n(n):
    return np.sin(n)

def seq_minus_one_pow_n_plus_one_over_n(n):
    return (-1) ** n + 1.0 / n

SEQUENCES = {
    "a_n = 1/n (zbieżny do 0)": {"func": seq_one_over_n, "type": "convergent", "limit": 0.0},
    "a_n = (n-1)/n (zbieżny do 1)": {"func": seq_n_minus_1_over_n, "type": "convergent", "limit": 1.0},
    "a_n = (-1)^n / n (naprzemienny, zbieżny do 0)": {"func": seq_alt_over_n, "type": "convergent", "limit": 0.0},
    "a_n = (1/2)^n (geometryczny, zbieżny do 0)": {"func": seq_geom_half, "type": "convergent", "limit": 0.0},
    "a_n = (1 + 1/n)^n (zbieżny do e)": {"func": seq_one_plus_one_over_n_pow_n, "type": "convergent", "limit": np.e},
    "a_n = n (rozbieżny do +∞)": {"func": seq_n, "type": "divergent_inf", "limit": None},
    "a_n = n^2 (rozbieżny do +∞)": {"func": seq_n2, "type": "divergent_inf", "limit": None},
    "a_n = (-1)^n (oscylujący, brak granicy)": {"func": seq_minus_one_pow_n, "type": "oscillating", "limit": None},
    "a_n = sin(n) (oscylujący, brak granicy)": {"func": seq_sin_n, "type": "oscillating", "limit": None},
    "a_n = (-1)^n + 1/n (oscylujący, brak granicy)": {"func": seq_minus_one_pow_n_plus_one_over_n, "type": "oscillating", "limit": None},
}

# --- Panel boczny ------------------------------------------------------

st.sidebar.header("Ustawienia ciągu")

seq_name = st.sidebar.selectbox("Wybierz ciąg:", list(SEQUENCES.keys()))

N_max = st.sidebar.slider("Liczba wyświetlanych wyrazów (N_max)", 10, 300, 60, 10)

seq_info = SEQUENCES[seq_name]
seq_type = seq_info["type"]
limit = seq_info["limit"]

if seq_type == "convergent":
    eps = st.sidebar.slider("Wybierz ε", 0.01, 1.0, 0.2, 0.01)
else:
    eps = None

# --- Obliczenia --------------------------------------------------------

n_values = np.arange(1, N_max + 1)
a_values = seq_info["func"](n_values)

if seq_type == "convergent":
    inside = np.abs(a_values - limit) < eps
    outside = ~inside

# --- Wykres ------------------------------------------------------------

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(n_values, a_values, linestyle="--", marker="o", alpha=0.4)

if seq_type == "convergent":
    ax.axhline(limit, linestyle="--")
    ax.fill_between(n_values, limit - eps, limit + eps, alpha=0.15)
    ax.scatter(n_values[inside], a_values[inside], label="W pasie ε")
    ax.scatter(n_values[outside], a_values[outside], marker="x", label="Poza pasem ε")
    ax.legend()

ax.set_xlabel("n")
ax.set_ylabel("aₙ")
ax.set_title(seq_name)
ax.grid(True)

st.pyplot(fig)
