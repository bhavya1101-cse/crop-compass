import { useEffect, useState } from 'react';

function History() {
  const [entries, setEntries] = useState([]);

  useEffect(() => {
    fetch('http://127.0.0.1:8000/history')
      .then(res => res.json())
      .then(setEntries);
  }, []);

  return (
    <div style={{ padding: '2rem', fontFamily: 'sans-serif' }}>
      <h2>📜 History</h2>
      {entries.length === 0 && <p>No past decisions yet.</p>}
      {entries.map((e, i) => (
        <div key={i} style={{ borderBottom: '1px solid #ddd', padding: '0.5rem 0' }}>
          <strong>{e.recommendation}</strong> — ₹{e.current_price}/kg vs break-even ₹{e.break_even_price}
          <br /><small>{new Date(e.timestamp).toLocaleString()}</small>
        </div>
      ))}
    </div>
  );
}

export default History;