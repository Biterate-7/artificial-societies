// Add-on to browser_driver.js: does the per-chat metadata checks in the page and returns a compact
// record (label, chat uuid, reply, reply SHA-256, short hash of the chat history, content types, time)
// when every check passes, or the full record when any check fails (p2.py then rejects it).
P2.compact = async (it, r) => {
  const bad = []; const chk = (c, n) => { if (!c) bad.push(n); };
  chk(r.n_human === it.n && r.n_assistant === it.n, 'n'); chk(r.model === 'claude-opus-5-5', 'model');
  chk(r.effort === 'high', 'effort'); chk(r.thinking_mode === 'auto' && r.effective_thinking_mode === 'auto', 'thinking');
  chk(r.memory_setting === false, 'memory'); chk(!r.is_temporary, 'temporary'); chk(r.project === null, 'project');
  chk(r.human_attachments === 0, 'attachments'); chk(r.stop_reason === 'end_turn', 'stop'); chk(r.linear, 'linear');
  chk(r.human_sha === it.sha, 'sent_text'); chk(r.web_search === true, 'web_search_setting');
  const hist = []; r.prior_human_shas.forEach((h, i) => hist.push(h, r.prior_reply_shas[i]));
  if (bad.length) return Object.assign(r, { failed_checks: bad });
  return { label: r.label, u: r.conv_uuid, reply: r.reply, rs: r.reply_sha,
    hist: hist.length ? (await P2.hex(hist.join(','))).slice(0, 16) : '', ct: r.content_types.join(','), at: r.created_at };
};
P2.runAll = async () => {
  const items = JSON.parse(localStorage.P2items), res = JSON.parse(localStorage.P2res || '[]');
  window.P2state = 'running';
  for (const it of items) {
    if (res.some(r => r.label === it.label)) continue;
    try { res.push(await P2.compact(it, await P2.sendOne(it))); }
    catch (err) { res.push({ label: it.label, error: String(err), url: location.href }); localStorage.P2res = JSON.stringify(res); window.P2state = 'error'; return; }
    localStorage.P2res = JSON.stringify(res);
  }
  window.P2state = 'done';
};
'ok2';
