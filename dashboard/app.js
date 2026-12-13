const policy = document.querySelector('#policy');
const frame = document.querySelector('#frame');
const canvas = document.querySelector('#canvas');
const ctx = canvas.getContext('2d');
let data, timer;

function draw() {
  const rows = data.runs[policy.value];
  const row = rows[Number(frame.value)];
  document.querySelector('#position').textContent = `${Number(frame.value) + 1} / ${rows.length}`;
  document.querySelector('#details').textContent = `${row.request_id} · Route: ${row.route} · Lý do: ${row.fallback_reason || '—'} · Uncertainty: ${row.uncertainty.toFixed(3)}`;
  const groups = [row.history.map(p => [p[1], p[2]]), row.truth.map(p => [p[1], p[2]]), row.prediction];
  const points = groups.flat();
  const xs = points.map(p => p[0]), ys = points.map(p => p[1]);
  const minX = Math.min(...xs) - 1, maxX = Math.max(...xs) + 1;
  const minY = Math.min(...ys) - 1, maxY = Math.max(...ys) + 1;
  const scale = Math.min((canvas.width - 80) / (maxX - minX), (canvas.height - 80) / (maxY - minY));
  const project = p => [40 + (p[0] - minX) * scale, canvas.height - 40 - (p[1] - minY) * scale];
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  groups.forEach((group, i) => {
    const line = i ? [groups[0].at(-1), ...group] : group;
    ctx.strokeStyle = ['#71aaff', '#54d5a1', '#ffb86b'][i]; ctx.fillStyle = ctx.strokeStyle; ctx.lineWidth = 3;
    ctx.beginPath(); line.forEach((p, j) => { const [x,y] = project(p); j ? ctx.lineTo(x,y) : ctx.moveTo(x,y); }); ctx.stroke();
    group.forEach(p => { const [x,y] = project(p); ctx.beginPath(); ctx.arc(x,y,4,0,2*Math.PI); ctx.fill(); });
  });
}

fetch('../results/benchmark.json').then(r => { if (!r.ok) throw Error('Chưa có kết quả benchmark.'); return r.json(); }).then(result => {
  data = result;
  for (const name of Object.keys(data.runs)) { const option = document.createElement('option'); option.value = option.textContent = name; policy.append(option); }
  for (const s of data.summary) {
    const tr = document.createElement('tr');
    [s.policy, s.ade.toFixed(3), s.fde.toFixed(3), s.simulated_p95_ms.toFixed(1), s.estimated_bytes, s.simulated_cost_usd.toFixed(3), `${s.remote_successes} / ${s.remote_attempts}`, s.fallbacks].forEach(v => { const td = document.createElement('td'); td.textContent = v; tr.append(td); });
    document.querySelector('#summary').append(tr);
  }
  function updatePolicy() { frame.max = data.runs[policy.value].length - 1; frame.value = Math.min(Number(frame.value), Number(frame.max)); draw(); }
  policy.addEventListener('change', updatePolicy); frame.addEventListener('input', draw); updatePolicy();
  document.querySelector('#play').addEventListener('click', e => {
    if (timer) { clearInterval(timer); timer = null; e.target.textContent = 'Phát'; return; }
    e.target.textContent = 'Dừng'; timer = setInterval(() => { frame.value = (Number(frame.value) + 1) % (Number(frame.max) + 1); draw(); }, 400);
  });
}).catch(err => { document.querySelector('#error').textContent = `${err.message} Hãy chạy python -m edgeflow benchmark trước, rồi tải lại trang.`; });
