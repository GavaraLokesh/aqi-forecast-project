const API_KEY = "PASTE_YOUR_API_KEY_HERE";

let chart;

async function getAQI(){
    let city = document.getElementById("city").value;

    // Get coordinates
    let geo = await fetch(`https://api.openweathermap.org/geo/1.0/direct?q=${city}&limit=1&appid=${API_KEY}`);
    let geoData = await geo.json();

    let lat = geoData[0].lat;
    let lon = geoData[0].lon;

    // Get pollution data
    let res = await fetch(`https://api.openweathermap.org/data/2.5/air_pollution?lat=${lat}&lon=${lon}&appid=${API_KEY}`);
    let data = await res.json();

    let comp = data.list[0].components;

    let input = {
        pm25: comp.pm2_5,
        pm10: comp.pm10,
        no2: comp.no2,
        co: comp.co
    };

    // Send to backend
    let pred = await fetch("http://127.0.0.1:5000/predict",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify(input)
    });

    let result = await pred.json();

    document.getElementById("result").innerText =
        "Predicted AQI: " + result.aqi;

    // Graph
    if(chart) chart.destroy();

    chart = new Chart(document.getElementById("chart"), {
        type:"line",
        data:{
            labels:["Now","+1","+2","+3"],
            datasets:[{
                label:"AQI Prediction",
                data:[result.aqi, result.aqi+5, result.aqi+10, result.aqi+8]
            }]
        }
    });
}