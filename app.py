
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt

# --- Ustawienia strony -------------------------------------------------
st.set_page_config(
    page_title="Granica ciągu – wizualizacja ε–N",
    layout="wide"
)

st.title("Granica ciągu liczbowego – interaktywna wizualizacja definicji ε–N")

st.markdown(
    r"""
Aplikacja ma pomóc **intuicyjnie zrozumieć definicję granicy ciągu**:

\[
\lim_{n\to\infty} a_n = g 
\quad\Longleftrightarrow\quad
\forall_{\varepsilon>0}\ \exists_{n_0}\ \forall_{n>n_0}\ |a_n - g| < \varepsilon.
\]

- Dla ciągów **zbieżnych** rysujemy **pas ε wokół granicy** i zaznaczamy, które wyrazy ciągu do niego wpadają.
- Dla ciągów **rozbieżnych / oscylujących bez granicy** pokazujemy tylko wykres, z komentarzem, czemu pas ε nie ma sensu w sensie definicji granicy.
"""
)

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
    "a_n = 1/n (zbieżny do 0)": {
        "func": seq_one_over_n,
        "type": "convergent",
        "limit": 0.0
    },
    "a_n = (n-1)/n (zbieżny do 1)": {
        "func": seq_n_minus_1_over_n,
        "type": "convergent",
        "limit": 1.0
    },
    "a_n = (-1)^n / n (naprzemienny, zbieżny do 0)": {
        "func": seq_alt_over_n,
        "type": "convergent",
        "limit": 0.0
    },
    "a_n = (1/2)^n (geometryczny, zbieżny do 0)": {
        "func": seq_geom_half,
        "type": "convergent",
        "limit": 0.0
    },
    "a_n = (1 + 1/n)^n (zbieżny do e)": {
        "func": seq_one_plus_one_over_n_pow_n,
        "type": "convergent",
        "limit": np.e
    },
    "a_n = n (rozbieżny do +∞)": {
        "func": seq_n,
        "type": "divergent_inf",
        "limit": None
    },
    "a_n = n^2 (rozbieżny do +∞)": {
        "func": seq_n2,
        "type": "divergent_inf",
        "limit": None
    },
    "a_n = (-1)^n (oscylujący, brak granicy)": {
        "func": seq_minus_one_pow_n,
        "type": "oscillating",
        "limit": None
    },
    "a_n = sin(n) (oscylujący, brak granicy)": {
        "func": seq_sin_n,
        "type": "oscillating",
        "limit": None
    },
    "a_n = (-1)^n + 1/n (oscylujący, brak granicy)": {
        "func": seq_minus_one_pow_n_plus_one_over_n,
        "type": "oscillating",
        "limit": None
    },
}

# --- Panel boczny: wybór ciągu i parametrów ----------------------------

st.sidebar.header("Ustawienia ciągu")

seq_name = st.sidebar.selectbox(
    "Wybierz ciąg:",
    list(SEQUENCES.keys())
)

N_max = st.sidebar.slider(
    "Liczba wyświetlanych wyrazów (N_max)",
    min_value=10,
    max_value=300,
    value=60,
    step=10
)

seq_info = SEQUENCES[seq_name]
seq_type = seq_info["type"]
limit = seq_info["limit"]

if seq_type == "convergent":
    eps = st.sidebar.slider(
        "Wybierz ε (szerokość pasa wokół granicy)",
        min_value=0.01,
        max_value=1.0,
        value=0.2,
        step=0.01
    )
else:
    eps = None  # nie używamy

st.sidebar.markdown("---")
st.sidebar.markdown(
    r"""
**Legenda (dla ciągów zbieżnych)**

- Zielone punkty: wyrazy spełniające \(|a_n - g| < arepsilon\).
- Czerwone punkty: wyrazy niespełniające warunku.
- Szary pas: przedział \((g - arepsilon, g + arepsilon)\).
"""
)

# --- Obliczenia --------------------------------------------------------

n_values = np.arange(1, N_max + 1)
a_values = seq_info["func"](n_values)

if seq_type == "convergent":
    # maska: czy dany wyraz wpada do pasa epsilonowego
    inside = np.abs(a_values - limit) < eps
    outside = ~inside

    # próba znalezienia n0 z definicji (w obrębie wybranego zakresu)
    n0_candidate = None
    if np.any(inside):
        # dla każdego n0 sprawdzamy, czy dla wszystkich n>n0 (do N_max) jest inside
        for idx, n0 in enumerate(n_values):
            mask_after = n_values > n0
            if not np.any(mask_after):
                continue
            if np.all(inside[mask_after]):
                n0_candidate = n0
                break

# --- Rysowanie ---------------------------------------------------------

col_plot, col_text = st.columns([2, 1])

with col_plot:
    fig, ax = plt.subplots(figsize=(8, 5))

    # Oś x to indeksy n
    ax.set_xlabel("n (numer wyrazu ciągu)")
    ax.set_ylabel("a_n")

    # Dla wszystkich przypadków rysujemy sam ciąg
    ax.plot(n_values, a_values, linestyle="--", marker="o", alpha=0.3)

    if seq_type == "convergent":
        # Pas epsilonowy wokół granicy
        ax.axhline(limit, color="black", linestyle="--", linewidth=1)
        ax.fill_between(
            n_values,
            limit - eps,
            limit + eps,
            alpha=0.15
        )

        # Punkty wewnątrz pasa (zielone)
        ax.scatter(
            n_values[inside],
            a_values[inside],
            s=50,
            label="|a_n - g| < ε",
        )

        # Punkty poza pasem (czerwone)
        ax.scatter(
            n_values[outside],
            a_values[outside],
            s=50,
            marker="x",
            label="|a_n - g| ≥ ε",
        )

        # Opis granicy i ε
        ax.set_title(
            f"{seq_name}\nGranica g ≈ {limit:.4f}, ε = {eps}"
        )
        ax.legend(loc="best")

    else:
        # Ciągi bez granicy / rozbieżne – bez pasa epsilonowego
        ax.set_title(f"{seq_name}\nCiąg niezbieżny (brak skończonej granicy)")

    ax.grid(True, linestyle=":", alpha=0.5)
    st.pyplot(fig)

with col_text:
    st.subheader("Interpretacja")

    st.markdown(f"**Wybrany ciąg:** `{seq_name}`")

    if seq_type == "convergent":
        st.markdown(
            rf"""
Ciąg jest **zbieżny** do granicy \(g pprox {limit:.4f}\).

Dla wybranego \(arepsilon = {eps:.2f}\) rozważamy pas:
\[
(g - arepsilon,\; g + arepsilon) = ({limit - eps:.4f},\; {limit + eps:.4f}).
\]

- Zielone punkty spełniają warunek \(|a_n - g| < arepsilon\).
- Czerwone punkty warunku **nie spełniają**.
"""
        )

        count_inside = int(np.sum(inside))
        count_outside = int(np.sum(~inside))
        st.markdown(
            f"- Liczba wyrazów **w pasie** ε: `{count_inside}` z `{N_max}`.\n"
            f"- Liczba wyrazów **poza pasem** ε: `{count_outside}`."
        )

        if n0_candidate is not None:
            st.markdown(
                rf"""
Dla wybranego zakresu \(n = 1,\dots,{N_max}\) minimalne 
\(n_0\) spełniające warunek definicji:

\[
orall_{n > n_0}\ |a_n - g| < arepsilon
\]

wynosi: **n₀ = {n0_candidate}**.

Oznacza to, że wszystkie wyrazy ciągu o numerach \(n > {n0_candidate}\)
wpadają do pasa ε.
"""
            )
        else:
            st.markdown(
                rf"""
Dla wybranego \(arepsilon\) i maksymalnego indeksu \(N_\max = {N_max}\)
**nie udało się znaleźć** takiego \(n_0\), aby dla wszystkich \(n>n_0\)
z zakresu \(1,\dots,{N_max}\) zachodziło \(|a_n - g| < arepsilon\).

Możesz spróbować:
- zwiększyć \(N_\max\),
- lub wybrać większe \(arepsilon\),
aby zobaczyć, jak zmienia się zachowanie ciągu.
"""
            )

        st.info(
            "Spróbuj zmieniać ε i N_max, aby zobaczyć, jak zmienia się minimalne n₀ "
            "i jak formalna definicja zbieżności przekłada się na obrazek."
        )

    elif seq_type == "divergent_inf":
        st.markdown(
            r"""
Ciąg jest **rozbieżny do \(+\infty\)**.

Intuicyjnie oznacza to, że wyrazy ciągu rosną bez ograniczeń.
W sensie formalnym:

\[
\lim_{n	o\infty} a_n = \infty
\quad\Longleftrightarrow\quad
orall_{M>0}\ \exists_{n_0}\ orall_{n>n_0}\ a_n > M.
\]

Tutaj **nie ma skończonej liczby \(g\)**, wokół której można by narysować
pas \(arepsilon\) obejmujący „prawie wszystkie” wyrazy ciągu.
"""
        )
        st.info(
            "Zwróć uwagę, że punkty na wykresie oddalają się coraz bardziej od osi poziomej – "
            "to ilustracja rozbieżności do nieskończoności."
        )

    else:  # oscillating
        st.markdown(
            r"""
Ciąg jest **oscylujący i nie ma granicy**.

Oznacza to, że nie istnieje taka liczba \(g\), dla której 
dla każdego \(arepsilon>0\) można by znaleźć \(n_0\) z warunkiem:

\[
orall_{n>n_0}\ |a_n - g| < arepsilon.
\]

Na wykresie:

- Widać, że wyrazy ciągu „skaczą” między różnymi wartościami
  i nie stabilizują się przy jednej liczbie.
- Dlatego pas \(arepsilon\) wokół jakiejkolwiek liczby nie obejmie „od pewnego momentu”
  wszystkich wyrazów ciągu.
"""
        )
        st.info(
            "Porównaj kształt tego wykresu z ciągami zbieżnymi – zobaczysz, "
            "że tutaj nie ma tendencji do ustalenia się przy jednej wartości."
        )

st.markdown("---")
st.markdown(
    r"""
**Pomysł na pracę własną:**

- Zmień typ ciągu i obserwuj, jak zmienia się jego zachowanie.
- Zastanów się, dla których ciągów definicja z ε i n₀ działa,
  a dla których nie da się wybrać granicy \(g\) tak, by warunek był spełniony.
"""
)
