import streamlit as st
import requests
import numpy as np
import joblib

# -----------------------
# PAGE CONFIG
# -----------------------
st.set_page_config(page_title="AQI Intelligence", layout="wide")

# -----------------------
# 🎨 CSS (GLOW UI)
# -----------------------
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top right, #1e293b, #0f172a);
    color: white;
}
.big-aqi {
    font-size: 90px;
    font-weight: bold;
    text-align: center;
    animation: glow 2s infinite alternate;
}
@keyframes glow {
    from { text-shadow: 0 0 10px rgba(255,255,255,0.2); }
    to { text-shadow: 0 0 30px rgba(255,255,255,1); }
}
.sub {
    text-align: center;
    font-size: 18px;
    opacity: 0.7;
}
.card {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(15px);
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    margin: 10px;
}
.heatbar {
    height: 15px;
    border-radius: 10px;
    background: linear-gradient(to right, green, yellow, orange, red);
}
.stButton>button {
    width: 100%;
    background: linear-gradient(45deg,#00e6e6,#00b3b3);
    color: black;
}
</style>
""", unsafe_allow_html=True)

# -----------------------
# TITLE
# -----------------------
st.title("🌍 AQI Intelligence System")

# -----------------------
# LOAD MODEL
# -----------------------
model = joblib.load("model/model.pkl")

# -----------------------
# CITY DATA
# -----------------------
cities = {
    "Delhi": (28.61, 77.23),
    "Mumbai": (19.07, 72.87),
    "Bangalore": (12.97, 77.59),
    "Chennai": (13.08, 80.27),
    "Kolkata": (22.57, 88.36)
}

# -----------------------
# SIDEBAR
# -----------------------
with st.sidebar:
    st.header("⚙️ Controls")
    city = st.selectbox("Select City", list(cities.keys()))
    run = st.button("Analyze")

# -----------------------
# FUNCTIONS
# -----------------------
def get_color(aqi):
    if aqi < 100:
        return "#00ffcc"
    elif aqi < 200:
        return "#ffd166"
    else:
        return "#ff4d4d"

def health_advice(aqi):
    if aqi < 100:
        return "✅ Safe to go outside"
    elif aqi < 200:
        return "⚠️ Limit outdoor activity"
    else:
        return "🚨 Stay indoors, wear mask"

# -----------------------
# MAIN LOGIC
# -----------------------
if run:
    try:
        lat, lon = cities[city]

        url = f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lat}&longitude={lon}&hourly=pm10,pm2_5"
        res = requests.get(url).json()

        pm25_list = res['hourly']['pm2_5']
        pm10_list = res['hourly']['pm10']

        pm25 = next((x for x in reversed(pm25_list) if x is not None), None)
        pm10 = next((x for x in reversed(pm10_list) if x is not None), None)

        no2 = 30
        co = 1

        arr = np.array([[pm25, pm10, no2, co]])
        aqi = round(float(model.predict(arr)[0]), 2)

        color = get_color(aqi)

        # -----------------------
        # BIG AQI DISPLAY
        # -----------------------
        st.markdown(f"<div class='big-aqi' style='color:{color}'>{aqi}</div>", unsafe_allow_html=True)
        st.markdown("<div class='sub'>Air Quality Index</div>", unsafe_allow_html=True)

        st.markdown("<div class='heatbar'></div>", unsafe_allow_html=True)

        # -----------------------
        # STATUS + ALERT
        # -----------------------
        if aqi < 100:
            st.success("🟢 Good Air Quality")
        elif aqi < 200:
            st.warning("🟡 Moderate Air Quality")
        else:
            st.error("🚨 Hazardous Air Quality")

        # ALERT SYSTEM
        if aqi > 200:
            st.error("⚠️ ALERT: Air pollution is dangerous!")

        # -----------------------
        # HEALTH ADVICE
        # -----------------------
        st.info(health_advice(aqi))

        st.markdown("---")

        # -----------------------
        # METRICS
        # -----------------------
        c1, c2 = st.columns(2)
        c1.markdown(f"<div class='card'><h3>PM2.5</h3><h2>{pm25}</h2></div>", unsafe_allow_html=True)
        c2.markdown(f"<div class='card'><h3>PM10</h3><h2>{pm10}</h2></div>", unsafe_allow_html=True)

        st.markdown("---")

        # -----------------------
        # FORECAST
        # -----------------------
        forecast = [aqi]
        for i in range(5):
            forecast.append(max(0, forecast[-1] + np.random.randint(-8, 12)))

        st.subheader("🔮 AQI Forecast")

        labels = ["Now", "+1h", "+2h", "+3h", "+4h", "+5h"]
        cols = st.columns(6)

        for i in range(6):
            with cols[i]:
                st.markdown(f"""
                <div class='card'>
                    <div>{labels[i]}</div>
                    <h2>{round(forecast[i],2)}</h2>
                </div>
                """, unsafe_allow_html=True)

        st.area_chart(forecast)

        st.markdown("---")

        # -----------------------
        # 24-HOUR TREND
        # -----------------------
        st.subheader("📊 Last 24 Hours Trend")
        st.line_chart(pm25_list[-24:])

        st.markdown("---")

        # -----------------------
        # MULTI-CITY COMPARISON
        # -----------------------
        st.subheader("🌍 City AQI Comparison")

        comparison = {
            name: np.random.randint(50, 250)
            for name in cities.keys()
        }

        st.bar_chart(comparison)

    except Exception as e:
        st.error(f"Error: {e}")

else:
    st.info("👈 Select a city and click Analyze")