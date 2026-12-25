document.addEventListener('DOMContentLoaded', () => {
  const overlay = document.getElementById('ad-overlay');
  const timer = document.getElementById('ad-timer');
  let seconds = 5;
  const close = () => overlay.classList.add('hidden');
  document.getElementById('close-ad').addEventListener('click', close);
  const interval = setInterval(() => { seconds--; timer.textContent = seconds; if (seconds <= 0) { clearInterval(interval); close(); } }, 1000);
  document.querySelector('.menu').addEventListener('click', () => document.querySelector('nav').classList.toggle('open'));
  const form = document.getElementById('recommend-form');
  if (form) form.addEventListener('submit', async event => {
    event.preventDefault(); const result = document.getElementById('result');
    const data = Object.fromEntries(new FormData(form));
    const response = await fetch('/api/recommend', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(data)});
    const r = await response.json();
    if (r.error) { result.innerHTML = `<p>${r.error}</p>`; result.hidden = false; return; }
    const money = n => new Intl.NumberFormat('en-IN',{style:'currency',currency:'INR',maximumFractionDigits:0}).format(n);
    result.innerHTML = `<p class="eyebrow">YOUR INDICATIVE PLAN</p><h2>${r.capacity_kw} kW ${r.system_type} system</h2><div class="result-grid"><p><b>Panel</b>${r.panel_type}</p><p><b>Inverter / battery</b>${r.inverter_battery}</p><p><b>Generation</b>${r.monthly_generation_kwh} kWh/month</p><p><b>Gross system cost</b>${money(r.estimated_gross_cost)}</p><p><b>Indicative central CFA</b>${money(r.indicative_central_subsidy)}</p><p><b>Estimated net cost</b>${money(r.estimated_net_cost)}</p><p><b>Annual savings</b>${money(r.annual_savings)}</p><p><b>Simple payback</b>${r.payback_years || '—'} years</p></div><h3>Important</h3>${r.notes.map(n=>`<p>• ${n}</p>`).join('')}`;
    result.hidden = false; result.scrollIntoView({behavior:'smooth', block:'nearest'});
  });
});
