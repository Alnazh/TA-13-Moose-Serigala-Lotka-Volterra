from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from scipy.integrate import solve_ivp

st.set_page_config(page_title="Simulasi Moose dan Serigala", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv(Path(__file__).parent / "isro-WolfMoosePopulationsfrom1980Updatedthru20261.csv", na_values="N/A")
    df.columns = ["tahun", "moose", "serigala"]
    df[["moose", "serigala"]] = df[["moose", "serigala"]].interpolate()
    return df


def lotka_volterra(t, z, alpha, beta, delta, gamma):
    x, y = z
    return [alpha * x - beta * x * y, delta * x * y - gamma * y]


df = muat_data()
data = df[df["tahun"] >= 1982].reset_index(drop=True)
t = (data["tahun"] - 1982).to_numpy(float)
x_data = data["moose"].to_numpy() / 100
y_data = data["serigala"].to_numpy(float)

st.title("Simulasi Predator-Prey: Moose dan Serigala di Isle Royale")
st.write("Geser parameter di samping untuk melihat pengaruhnya pada model Lotka-Volterra.")

terbaik = {"alpha": 0.29042, "beta": 0.01583, "delta": 0.01860, "gamma": 0.19562}


def reset():
    st.session_state.update(terbaik)


for nama, nilai in terbaik.items():
    st.session_state.setdefault(nama, nilai)

st.sidebar.header("Parameter")
alpha = st.sidebar.slider("α (pertumbuhan moose)", 0.05, 1.0, step=0.00001, format="%.5f", key="alpha")
beta = st.sidebar.slider("β (pemangsaan)", 0.001, 0.05, step=0.00001, format="%.5f", key="beta")
delta = st.sidebar.slider("δ (pertumbuhan serigala)", 0.001, 0.05, step=0.00001, format="%.5f", key="delta")
gamma = st.sidebar.slider("γ (kematian serigala)", 0.05, 1.0, step=0.00001, format="%.5f", key="gamma")
st.sidebar.button("Kembalikan ke hasil tuning", on_click=reset)

sol = solve_ivp(lotka_volterra, (t[0], t[-1]), [x_data[0], y_data[0]], t_eval=t,
                args=(alpha, beta, delta, gamma), rtol=1e-8, atol=1e-10)

if not sol.success:
    st.error("Simulasi gagal. Coba ubah nilai parameter.")
    st.stop()

x_sim, y_sim = sol.y


def r2(asli, sim):
    return 1 - np.sum((asli - sim) ** 2) / np.sum((asli - asli.mean()) ** 2)


kol = st.columns(2)
kol[0].metric("R² moose", f"{r2(x_data, x_sim):.3f}")
kol[1].metric("R² serigala", f"{r2(y_data, y_sim):.3f}")

st.subheader("Data Asli dan Simulasi")
fig, ax = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
ax[0].plot(data["tahun"], x_data * 100, "--o", color="tab:blue", label="Data asli")
ax[0].plot(data["tahun"], x_sim * 100, color="black", label="Simulasi")
ax[0].set_ylabel("Moose")
ax[1].plot(data["tahun"], y_data, "--o", color="tab:red", label="Data asli")
ax[1].plot(data["tahun"], y_sim, color="black", label="Simulasi")
ax[1].set_ylabel("Serigala")
ax[1].set_xlabel("Tahun")
for a in ax:
    a.legend()
    a.grid(alpha=0.3)
st.pyplot(fig)
plt.close(fig)

st.subheader("Phase Portrait")
fig2, ax2 = plt.subplots(figsize=(7, 5))
ax2.plot(x_data * 100, y_data, "o--", color="gray", alpha=0.6, label="Data asli")
ax2.plot(x_sim * 100, y_sim, color="black", label="Simulasi")
ax2.scatter(gamma / delta * 100, alpha / beta, color="orange", s=90, label="Titik keseimbangan", zorder=3)
ax2.set_xlabel("Moose")
ax2.set_ylabel("Serigala")
ax2.legend()
ax2.grid(alpha=0.3)
st.pyplot(fig2, width="content")
plt.close(fig2)

with st.expander("Lihat data"):
    st.dataframe(df, hide_index=True)
    st.caption("Sumber: National Park Service. Data 2021 dan 2025 diisi dengan interpolasi.")
