from fastapi.responses import HTMLResponse
from app.api import app

PAGE = """
<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>WatchAgent Weather</title>
<style>
  body { font-family: sans-serif; background: #0f172a; color: white; text-align: center; padding: 20px; }
  .card { display: inline-block; background: #1e293b; border-radius: 16px; padding: 24px; margin: 10px; min-width: 200px; }
  .temp { font-size: 48px; font-weight: bold; }
</style>
</head>
<body>
<h1>WatchAgent Weather</h1>
<p id="status">Loading...</p>
<div id="cards"></div>
<script>
const cities = [
  ["Toronto", 43.65, -79.38],
  ["Ottawa", 45.42, -75.70],
  ["Vancouver", 49.28, -123.12]
];

async function update() {
  const status = document.getElementById("status");
  try {
    const url = "https://api.open-meteo.com/v1/forecast"
      + "?latitude=" + cities.map(c => c[1]).join(",")
      + "&longitude=" + cities.map(c => c[2]).join(",")
      + "&current=temperature_2m,apparent_temperature,wind_speed_10m";
    const response = await fetch(url);
    if (!response.ok) throw new Error();
    const data = await response.json();
    document.getElementById("cards").innerHTML = data.map((d, i) => `
      <div class="card">
        <h2>${cities[i][0]}</h2>
        <div class="temp">${d.current.temperature_2m}°C</div>
        <p>Feels like ${d.current.apparent_temperature}°C</p>
        <p>Wind ${d.current.wind_speed_10m} km/h</p>
      </div>`).join("");
    status.textContent = "Last checked: " + new Date().toLocaleTimeString();
  } catch (e) {
    status.textContent = "Could not load the weather. Trying again in 5 minutes.";
  }
}

update();
setInterval(update, 300000);
</script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def home():
    return PAGE
