// Phase 2 browser driver, run inside claude.ai in the Claude desktop app's built-in browser.
// It types nothing of its own: it pastes the planned message into the normal composer, checks the
// model label and the SHA-256 of the text, presses Send, waits for the reply, and reads the stored
// conversation back from claude.ai for the integrity checks done in p2.py.
window.P2 = (() => {
  const ORG = '133ec126-b8a9-456d-aec3-582433c32897';
  const PRE = 'You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.';
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const hex = async s => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))].map(b => b.toString(16).padStart(2, '0')).join('');
  const conv = u => fetch(`/api/organizations/${ORG}/chat_conversations/${u}?tree=True&rendering_mode=messages&render_all_tools=true`).then(r => r.json());
  const txt = m => m.content.filter(x => x.type === 'text').map(x => x.text).join('');
  async function waitFor(fn, ms = 20000) { const t0 = Date.now(); while (Date.now() - t0 < ms) { const v = fn(); if (v) return v; await sleep(250); } throw new Error('timeout waiting'); }
  const ed = () => document.querySelector('div.ProseMirror[contenteditable="true"]');
  async function goto(path) {
    if (location.pathname !== path) {
      const a = document.querySelector(`a[href="${path}"]`);
      if (a) a.click(); else { history.pushState({}, '', path); dispatchEvent(new PopStateEvent('popstate')); }
      await waitFor(() => location.pathname === path);
    }
    await sleep(2000);
  }
  async function summarize(label, uuid, c) {
    const ms = c.chat_messages, H = ms.filter(m => m.sender === 'human'), A = ms.filter(m => m.sender === 'assistant');
    const lh = H[H.length - 1], la = A[A.length - 1], reply = txt(la);
    return { label, conv_uuid: uuid, url: 'https://claude.ai/chat/' + uuid, n_human: H.length, n_assistant: A.length,
      human_sha: await hex(txt(lh)), reply, reply_sha: await hex(reply),
      prior_human_shas: await Promise.all(H.slice(0, -1).map(m => hex(txt(m)))),
      prior_reply_shas: await Promise.all(A.slice(0, -1).map(m => hex(txt(m)))),
      model: c.model, effort: c.settings.effort_level, thinking_mode: c.settings.thinking_mode,
      effective_thinking_mode: c.effective_thinking_mode, web_search: c.settings.enabled_web_search,
      memory_setting: c.settings.enabled_saffron, is_temporary: c.is_temporary, project: c.project_uuid || null,
      human_attachments: (lh.attachments || []).length + (lh.files || []).length, stop_reason: la.stop_reason,
      content_types: la.content.map(x => x.type === 'thinking' ? 'thinking:' + (x.thinking || '').length : x.type),
      linear: ms.every((m, i) => i === 0 || m.parent_message_uuid === ms[i - 1].uuid), created_at: la.created_at };
  }
  async function sendOne(it) {
    const text = it.text.split('§P').join(PRE);
    if (await hex(text) !== it.sha) throw new Error('text sha mismatch before send');
    await goto(it.conv_uuid ? '/chat/' + it.conv_uuid : '/new');
    const e = await waitFor(ed);
    if (e.innerText.trim() !== '') throw new Error('composer not empty');
    const mb = await waitFor(() => document.querySelector('button[aria-label^="Model:"]'));
    if (mb.getAttribute('aria-label') !== 'Model: Opus 5.5 High') throw new Error('model label ' + mb.getAttribute('aria-label'));
    if (it.conv_uuid) { const c0 = await conv(it.conv_uuid); if (c0.chat_messages.length !== 2 * (it.n - 1)) throw new Error('B chat has unexpected length'); }
    e.focus();
    const dt = new DataTransfer(); dt.setData('text/plain', text);
    e.dispatchEvent(new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true }));
    await sleep(700);
    const b = await waitFor(() => { const x = document.querySelector('button[aria-label="Send message"]'); return x && !x.disabled && x; });
    b.click();
    let uuid = it.conv_uuid;
    if (!uuid) { await waitFor(() => location.pathname.startsWith('/chat/'), 60000); uuid = location.pathname.split('/')[2]; }
    const t0 = Date.now(); let c;
    for (;;) {
      await sleep(3000); c = await conv(uuid); const ms = c.chat_messages || [], last = ms[ms.length - 1];
      if (ms.length >= 2 * it.n && last.sender === 'assistant' && last.stop_reason) break;
      if (Date.now() - t0 > 400000) throw new Error('reply timeout');
    }
    await waitFor(() => !document.querySelector('button[aria-label="Stop response"]'), 60000);
    return summarize(it.label, uuid, c);
  }
  async function run(key) {
    const items = JSON.parse(localStorage.P2items).filter(i => i.label.startsWith(key));
    const res = JSON.parse(localStorage['P2res_' + key] || '[]');
    window.P2state = 'running';
    for (const it of items) {
      if (res.some(r => r.label === it.label)) continue;
      try { res.push(await sendOne(it)); }
      catch (err) { res.push({ label: it.label, error: String(err), url: location.href }); localStorage['P2res_' + key] = JSON.stringify(res); window.P2state = 'error'; return; }
      localStorage['P2res_' + key] = JSON.stringify(res);
    }
    window.P2state = 'done';
  }
  return { run, sendOne, conv, hex, txt, summarize, PRE };
})();
'ok';
