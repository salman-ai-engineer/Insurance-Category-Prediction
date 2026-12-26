import html

import requests
import streamlit as st

st.set_page_config(
    page_title="INSURAI | Insurance Predictor",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

API_URL = "http://127.0.0.1:8000/predict"

# (accent color, soft background, message) for each category
LEVELS = {
    "low": ("#12966F", "#E3F6EF", "Your profile points to the lowest premium band."),
    "medium": ("#C98A04", "#FFF4D6", "Your profile points to a mid-range premium band."),
    "high": ("#D9482B", "#FFE9E3", "Your profile points to the highest premium band."),
}

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=Sora:wght@600;700&display=swap');
:root { --ink:#0E2A3B; --teal:#0F766E; --mint:#CFEFE6; --paper:#F3F7F6; --muted:#5F7380; --line:#DCE7E5; }

.stApp { background:var(--paper); color:var(--ink); color-scheme:light; }
header[data-testid="stHeader"] { background:transparent; }
.block-container { max-width:1060px; padding:2.5rem 1.25rem 3rem; }
html, body, p, label, input, button { font-family:'Manrope',sans-serif; }

.hero { background:linear-gradient(135deg,#0E2A3B 45%,#0F5F63); border-radius:28px; padding:40px 48px 96px;
  position:relative; overflow:hidden; }
.hero::after { content:""; position:absolute; width:380px; height:380px; right:-80px; top:-130px;
  border-radius:50%; border:55px solid rgba(111,224,200,.14); }
.logo { font:700 18px 'Sora',sans-serif; color:#6FE0C8; }
.hero h1 { font-family:'Sora',sans-serif; color:#fff; font-size:clamp(30px,5vw,46px); line-height:1.18;
  margin:24px 0 12px; padding:0; max-width:620px; }
.hero p { color:#C6D9E0; font-size:16px; line-height:1.7; max-width:520px; margin:0; }

div[data-testid="stForm"] { background:#fff; border:1px solid var(--line); border-radius:22px; padding:30px 34px;
  margin:-64px 20px 0; position:relative; z-index:2; box-shadow:0 24px 50px -24px rgba(14,42,59,.3); }
.group { font:600 18px 'Sora',sans-serif; color:var(--ink); margin-bottom:6px; }
.stApp [data-testid="stWidgetLabel"] p { color:var(--ink); font-weight:600; }
div[data-testid="stFormSubmitButton"] button { background:var(--teal); color:#fff; border:0; border-radius:12px;
  min-height:52px; margin-top:8px; }
div[data-testid="stFormSubmitButton"] button p { font-weight:700; font-size:16px; }
div[data-testid="stFormSubmitButton"] button:hover { background:#0B5C56; color:#fff; }
div[data-testid="stFormSubmitButton"] button:focus-visible { outline:3px solid #6FE0C8; outline-offset:2px; }

.result { margin:26px 20px 8px; background:#fff; border:1px solid var(--line); border-radius:22px; overflow:hidden;
  box-shadow:0 24px 50px -28px rgba(14,42,59,.35); }
.top { display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:24px; padding:30px 34px; }
.top small, .bars h3 + p, .stats small { color:var(--muted); font-size:14px; }
.top h2 { font:700 42px 'Sora',sans-serif; margin:2px 0 6px; padding:0; }
.top p { margin:0; color:var(--ink); }
.ring { width:142px; height:142px; border-radius:50%; display:grid; place-items:center; }
.ring > div { width:112px; height:112px; border-radius:50%; background:#fff; display:flex; flex-direction:column;
  justify-content:center; align-items:center; }
.ring b { font:700 28px 'Sora',sans-serif; color:var(--ink); }
.ring span { font-size:12px; color:var(--muted); }

.bars { padding:24px 34px 28px; border-top:1px solid var(--line); }
.bars h3 { font:600 17px 'Sora',sans-serif; color:var(--ink); margin:0 0 14px; padding:0; }
.row { display:grid; grid-template-columns:76px 1fr 48px; align-items:center; gap:14px; margin:12px 0;
  color:var(--ink); font-weight:600; }
.track { height:12px; background:#EDF2F2; border-radius:99px; overflow:hidden; }
.fill { height:100%; border-radius:99px; }
.row span:last-child { text-align:right; }

.stats { display:grid; grid-template-columns:repeat(3,1fr); background:#F7FAF9; border-top:1px solid var(--line); }
.stats > div { padding:18px 34px; }
.stats b { display:block; font-size:21px; color:var(--ink); }

.note { color:var(--muted); font-size:13px; line-height:1.7; text-align:center; margin-top:26px; }

/* Keep inputs light even when the device is in dark mode */
.stApp [data-baseweb="input"], .stApp [data-baseweb="base-input"], .stApp input,
.stApp [data-baseweb="select"] > div, .stApp [data-testid="stNumberInput"] button {
  background:#EDF2F2 !important; color:var(--ink) !important; -webkit-text-fill-color:var(--ink); }
.stApp [data-baseweb="select"] svg, .stApp [data-testid="stNumberInput"] button svg { color:var(--ink); fill:var(--ink); }
[data-baseweb="popover"] ul, [data-baseweb="popover"] li { background:#fff !important; color:var(--ink) !important; }
[data-baseweb="popover"] li:hover { background:var(--mint) !important; }
.stApp [data-testid="stRadio"] p, .stApp [data-testid="stExpander"] summary,
.stApp [data-testid="stSpinner"] { color:var(--ink) !important; }
.stApp [data-testid="stJson"] { background:#fff; border-radius:10px; padding:10px; }

@media (max-width:640px) {
  .block-container { padding:3.5rem .75rem 2rem; }
  .hero { padding:28px 22px 80px; border-radius:20px; }
  div[data-testid="stForm"], .result { margin-left:6px; margin-right:6px; }
  div[data-testid="stForm"] { padding:20px 16px; }
  .top, .bars { padding:22px 18px; }
  .stats > div { padding:14px 18px; }
}
</style>
""", unsafe_allow_html=True)

st.html("""
<div class="hero">
  <div class="logo">🛡️ INSURAI</div>
  <h1>Know your insurance premium category</h1>
  <p>Answer a few questions about yourself and our machine learning model
  will predict which premium category you fall into.</p>
</div>
""")

with st.form("insurance_form"):
    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.html('<div class="group">About you</div>')
        age = st.number_input("Age (years)", min_value=1, max_value=119, value=30, step=1)
        height = st.number_input("Height (meters)", min_value=0.5, max_value=2.49,
                                 value=1.70, step=0.01, format="%.2f")
        weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0, step=0.5)
        smoker = st.radio("Do you smoke?", [False, True], horizontal=True,
                          format_func=lambda x: "Yes" if x else "No")

    with col2:
        st.html('<div class="group">Work and location</div>')
        occupation = st.selectbox(
            "Occupation",
            ["private_job", "government_job", "business_owner", "freelancer",
             "student", "unemployed", "retired"],
            format_func=lambda x: x.replace("_", " ").title(),
        )
        income_lpa = st.number_input("Annual income (₹ lakh)", min_value=0.1, value=10.0, step=0.5)
        city = st.text_input("City", value="Mumbai", placeholder="For example, Kolkata")

    submitted = st.form_submit_button("Predict my category", use_container_width=True)


def show_result(data, bmi):
    category = str(data["predicted_category"])
    color, soft, message = LEVELS.get(category.lower(), ("#0F766E", "#E3F6EF", ""))
    confidence = float(data.get("confidence") or 0) * 100
    probabilities = {k.lower(): float(v) for k, v in (data.get("class_probabilities") or {}).items()}

    rows = "".join(
        f'<div class="row"><span>{name.title()}</span>'
        f'<div class="track"><div class="fill" style="width:{probabilities[name] * 100:.0f}%;'
        f'background:{LEVELS[name][0]}"></div></div>'
        f'<span>{probabilities[name] * 100:.0f}%</span></div>'
        for name in LEVELS if name in probabilities
    )
    bars = f'<div class="bars"><h3>Chance of each category</h3>{rows}</div>' if rows else ""

    st.html(f"""
    <div class="result">
      <div class="top" style="background:{soft}">
        <div>
          <small>Your predicted premium category</small>
          <h2 style="color:{color}">{html.escape(category)}</h2>
          <p>{message}</p>
        </div>
        <div class="ring" style="background:conic-gradient({color} {confidence:.0f}%, #fff 0)">
          <div><b>{confidence:.0f}%</b><span>confidence</span></div>
        </div>
      </div>
      {bars}
      <div class="stats">
        <div><small>BMI</small><b>{bmi:.1f}</b></div>
        <div><small>Age</small><b>{age}</b></div>
        <div><small>Smoker</small><b>{"Yes" if smoker else "No"}</b></div>
      </div>
    </div>
    """)


if submitted:
    if not city.strip():
        st.error("Enter your city, then predict again.")
    else:
        input_data = {
            "age": age,
            "weight": weight,
            "height": height,
            "income_lpa": income_lpa,
            "smoker": smoker,
            "city": city.strip(),
            "occupation": occupation,
        }
        try:
            with st.spinner("Checking your details..."):
                response = requests.post(API_URL, json=input_data, timeout=15)
            try:
                result = response.json()
            except ValueError:
                result = {}

            # The backend nests the prediction under "response"
            data = result.get("response", result)

            if response.status_code != 200:
                st.error(f"The prediction service returned error {response.status_code}.")
                st.json(result)
            elif not isinstance(data, dict) or data.get("predicted_category") is None:
                st.error("The response did not include a predicted category.")
                st.json(result)
            else:
                show_result(data, weight / height**2)
                with st.expander("View the details you submitted"):
                    st.json(input_data)
        except requests.exceptions.ConnectionError:
            st.error("Cannot connect to the backend. Start your FastAPI server and try again.")
        except requests.exceptions.Timeout:
            st.error("The request timed out. Please try again.")
        except requests.exceptions.RequestException as error:
            st.error(f"Request failed: {error}")

st.html("""
<div class="note">
  This is a model estimate, not an insurance quote.<br>
  INSURAI, built with Streamlit and FastAPI
</div>
""")
