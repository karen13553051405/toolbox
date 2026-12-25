'use strict';
const api = globalThis.browser ?? globalThis.chrome;
const t = (k, ...a) => api.i18n.getMessage(k, a.map(String));
document.documentElement.lang = api.i18n.getUILanguage();
for (const e of document.querySelectorAll('[data-t]')) e.textContent = t(e.dataset.t);
for (const e of document.querySelectorAll('[data-ph]')) e.placeholder = t(e.dataset.ph);
const $ = i => document.getElementById(i);
