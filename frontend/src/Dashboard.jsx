import { useState } from 'react';

const API = 'http://127.0.0.1:8000';

function Dashboard() {
  const [image, setImage] = useState(null);
  const [loading, setLoading] = useState(false);
  const [disease, setDisease] = useState(null);
  const [market, setMarket] = useState(null);
  const [profit, setProfit] = useState(null);
  const [decision, setDecision] = useState(null);
  const [error, setError] = useState(null);

  const crop = "Tomato";
  const marketName = "Warangal";
  const expectedYield = 500;

  const runAnalysis = async () => {
    if (!image) { setError("Please choose an image first."); return; }
    setError(null);
    setLoading(true);
    setDisease(null); setMarket(null); setProfit(null); setDecision(null);

    try {
      // 1. Disease detection
      const formData = new FormData();
      formData.append('file', image);
      const diseaseRes = await fetch(`${API}/analyze-crop`, { method: 'POST', body: formData });
      const diseaseData = await diseaseRes.json();
      setDisease(diseaseData);

      // 2. Market data
      const marketRes = await fetch(`${API}/market-data?crop=${crop}&market=${marketName}`);
      const marketData = await marketRes.json();
      setMarket(marketData);

      // 3. Market trend
      const trendRes = await fetch(`${API}/market-trend?crop=${crop}&market=${marketName}`);
      const trendData = await trendRes.json();

      // 4. Profitability
      const profitRes = await fetch(
        `${API}/profitability?expected_yield_kg=${expectedYield}&current_price=${marketData.current_price}`,
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ seeds: 2000, fertilizer: 4500, pesticides: 1500, labour: 5000, irrigation: 1000, transport: 1500 })
        }
      );
      const profitData = await profitRes.json();
      setProfit(profitData);

      // 5. Decision
      const decisionRes = await fetch(
        `${API}/decision?severity=${diseaseData.severity}&treatment_required=${diseaseData.treatment_required}` +
        `&price_trend=${trendData.trend}&current_price=${marketData.current_price}&break_even_price=${profitData.break_even_price}`
      );
      setDecision(await decisionRes.json());

    } catch (err) {
      setError("Something went wrong: " + err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ fontFamily: 'sans-serif', padding: '2rem', maxWidth: '800px', margin: '0 auto' }}>
      <h1>🌱 CropCompass Dashboard</h1>

      <div style={{ marginBottom: '1rem' }}>
        <input type="file" accept="image/*" onChange={(e) => setImage(e.target.files[0])} />
        <button onClick={runAnalysis} disabled={loading} style={{ marginLeft: '1rem' }}>
          {loading ? "Analyzing..." : "Analyze My Crop"}
        </button>
      </div>

      {error && <p style={{ color: 'red' }}>{error}</p>}

      {disease && (
        <div style={{ border: '1px solid #ccc', borderRadius: '8px', padding: '1rem', marginBottom: '1rem' }}>
          <h3>🌱 Crop Health</h3>
          <p><strong>{disease.disease}</strong> — {Math.round(disease.confidence * 100)}% confidence</p>
          <p>{disease.symptoms}</p>
          <p><em>{disease.action}</em></p>
        </div>
      )}

      {market && (
        <div style={{ border: '1px solid #ccc', borderRadius: '8px', padding: '1rem', marginBottom: '1rem' }}>
          <h3>💰 Market</h3>
          <p>Current price: ₹{market.current_price}/kg</p>
          <p>7-period average: ₹{market.average_price}/kg</p>
        </div>
      )}

      {profit && (
        <div style={{ border: '1px solid #ccc', borderRadius: '8px', padding: '1rem', marginBottom: '1rem' }}>
          <h3>🧮 Profitability</h3>
          <p>Break-even price: ₹{profit.break_even_price}/kg</p>
          <p>Estimated profit: ₹{profit.estimated_profit}</p>
          <p>Status: {profit.status === "below_break_even" ? "⚠️ Below break-even" : "✅ Above break-even"}</p>
        </div>
      )}

      {decision && (
        <div style={{ border: '2px solid orange', borderRadius: '12px', padding: '1.5rem' }}>
          <h2>🧠 TODAY'S DECISION: {decision.recommendation}</h2>
          <p>{decision.reason}</p>
        </div>
      )}
    </div>
  );
}

export default Dashboard;