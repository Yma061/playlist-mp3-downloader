// Playlist Manager — interface de bureau.
// Tout passe par le serveur local (server.py) : tâches, bibliothèque, synchro.

const I18N = {
  fr: {
    "nav.home": "Accueil", "nav.add": "Ajouter une playlist", "nav.excel": "Depuis Excel",
    "nav.library": "Bibliothèque", "nav.now": "En lecture", "nav.sync": "Synchro téléphone", "nav.settings": "Paramètres",
    "now.empty": "Rien en lecture", "now.emptySub": "Choisissez une playlist dans la bibliothèque pour lancer la musique.",
    "now.openLib": "Ouvrir la bibliothèque", "now.queue": "File d’attente", "now.count": "{n} / {total}",
    "now.from": "Depuis « {pl} »", "now.open": "Afficher l’écran En lecture",
    "now.play": "Lecture / pause", "now.prev": "Précédent", "now.next": "Suivant", "now.mute": "Couper le son",
    "now.shuffle": "Lecture aléatoire", "now.repeat": "Répéter",
    "now.repeat.off": "Répétition désactivée", "now.repeat.all": "Répéter la file", "now.repeat.one": "Répéter ce titre",
    "now.keys": "Espace : lecture/pause · ← → : 5 secondes · Ctrl + ← → : titre précédent/suivant · M : muet",
    "lib.search": "Rechercher un titre, un artiste ou un album", "lib.results": "{n} résultat(s)",
    "lib.noResult": "Aucun titre ne correspond.", "lib.shuffle": "Aléatoire", "lib.duration": "{m} min",
    "side.server": "Serveur Wi-Fi actif",
    "home.kicker": "Bienvenue",
    "home.title": "Vos playlists, <span class=\"grad\">partout avec vous</span>",
    "home.lead": "Ajoutez une playlist à partir d’un lien ou d’un fichier Excel, écoutez-la ici, puis envoyez-la sur votre téléphone.",
    "home.c1.t": "Ajouter depuis un lien", "home.c1.d": "Spotify, Deezer, Apple Music, SoundCloud ou YouTube : collez le lien, l’app s’occupe du reste.",
    "home.c2.t": "Depuis un fichier Excel", "home.c2.d": "Glissez votre fichier : les titres sont recherchés et téléchargés dans l’ordre.",
    "home.c3.t": "Envoyer sur le téléphone", "home.c3.d": "L’app Android détecte l’ordinateur toute seule, sur le même Wi-Fi.",
    "home.recent": "Activité récente", "home.empty": "Aucune activité pour l’instant. Ajoutez votre première playlist !",
    "add.kicker": "Ajouter une playlist", "add.title": "Collez un lien de playlist",
    "add.lead": "Le service est reconnu automatiquement. Choisissez ensuite si vous voulez les fichiers MP3 ou une playlist sur votre compte YouTube.",
    "add.ph": "https://open.spotify.com/playlist/…", "add.paste": "Coller",
    "add.dest": "Destination", "add.dest.mp3": "Fichiers MP3", "add.dest.yt": "Playlist YouTube",
    "add.name": "Nom de la playlist", "add.name.ph": "Laissez vide pour garder le nom d’origine",
    "add.start": "Lancer", "add.help": "Où trouver le lien ?",
    "add.unknown": "Lien non reconnu. Services acceptés : Spotify, Deezer, Apple Music, SoundCloud, YouTube.",
    "add.found": "{svc} détecté",
    "job.stop": "Arrêter", "job.log": "Journal détaillé", "job.retry": "Réessayer les titres manquants",
    "job.openFolder": "Ouvrir le dossier", "job.openYt": "Voir sur YouTube", "job.reading": "Lecture de la playlist…",
    "job.lessMin": "moins d’une minute", "job.mins": "{n} min",
    "job.st.done": "Terminé :", "job.st.stopped": "Arrêté :", "job.st.error": "Erreur :", "job.st.quota": "Quota YouTube atteint :",
    "job.st.running": "", "job.st.preparing": "",
    "xl.name.ph": "Obligatoire : nom du dossier créé",
    "yt.connected": "Compte connecté : les imports vers YouTube sont prêts.", "yt.reconnect": "Changer de compte",
    "yt.browser": "Terminez la connexion dans votre navigateur.",
    "yt.willLogin": "Une page de connexion Google va s’ouvrir dans votre navigateur.",
    "job.stats": "{done} / {total} titres · {fail} introuvable(s) · environ {eta} restante(s)",
    "job.doneStats": "{done} titres téléchargés · {fail} introuvable(s)",
    "job.sub": "{svc} → {dest}", "job.finished": "Terminé !",
    "xl.kicker": "Depuis Excel", "xl.title": "Téléchargez une liste depuis Excel",
    "xl.lead": "Chaque ligne de la colonne choisie est recherchée sur YouTube Music et téléchargée en MP3, dans l’ordre du fichier.",
    "xl.drop": "Glissez votre fichier Excel ici", "xl.drop.sub": "ou cliquez pour le choisir (.xlsx)",
    "xl.sheet": "Feuille", "xl.col": "Colonne des titres", "xl.row": "Première ligne", "xl.start": "Télécharger",
    "lib.kicker": "Bibliothèque", "lib.title": "Vos playlists",
    "lib.lead": "{n} playlist(s) · {t} titres · dans {dir}",
    "lib.empty": "Aucune playlist téléchargée pour l’instant.",
    "lib.tracks": "{n} titres · {size}", "lib.play": "Tout lire", "lib.delete": "Supprimer",
    "lib.confirm": "Supprimer la playlist « {name} » et ses fichiers ?", "lib.deleted": "Playlist supprimée",
    "sync.kicker": "Synchro téléphone", "sync.title": "Envoyez vos playlists sur Android",
    "sync.lead": "Le téléphone et l’ordinateur doivent être connectés au même réseau Wi-Fi. Rien ne passe par Internet.",
    "sync.ready": "Prêt à recevoir le téléphone", "sync.addr": "Adresse de cet ordinateur", "sync.copy": "Copier l’adresse",
    "sync.s1": "Ouvrez l’app Android et allez dans « Sync bureau ».",
    "sync.s2": "Touchez « Détecter automatiquement » (ou saisissez l’adresse ci-dessus).",
    "sync.s3": "Choisissez les playlists à copier, puis « Synchroniser ».",
    "sync.qr": "Sans l’app : scannez le QR code avec l’appareil photo pour écouter depuis le navigateur du téléphone.",
    "sync.pc": "Ordinateur", "sync.phone": "Téléphone", "sync.copied": "Adresse copiée",
    "set.kicker": "Paramètres", "set.title": "Préférences",
    "set.lang": "Langue", "set.lang.sub": "Langue de l’interface.",
    "set.theme": "Thème", "set.theme.sub": "Sombre comme le site, ou clair.", "set.dark": "Sombre", "set.light": "Clair",
    "set.folder": "Dossier de musique", "set.open": "Ouvrir",
    "set.yt": "Compte YouTube", "set.yt.sub": "Nécessaire pour créer des playlists YouTube.", "set.yt.btn": "Se connecter",
    "set.legal": "Utilisez uniquement des contenus que vous possédez ou que vous êtes autorisé à télécharger. Le respect des droits d’auteur et des conditions des plateformes relève de chaque utilisateur.",
    "help.title": "Où trouver le lien d’une playlist ?",
    "help.s1": "Ouvrez la playlist dans l’app ou sur le site du service.",
    "help.s2": "Touchez <strong>Partager</strong> puis <strong>Copier le lien</strong>.",
    "help.s3": "La playlist doit être <strong>publique</strong>. Exemple : <code>open.spotify.com/playlist/…</code>",
    "help.ok": "Compris",
    "mode.deezer": "Deezer", "mode.spotify": "Spotify", "mode.applemusic": "Apple Music",
    "mode.soundcloud": "SoundCloud", "mode.youtube": "YouTube", "mode.excel": "Excel",
  },
  en: {
    "nav.home": "Home", "nav.add": "Add a playlist", "nav.excel": "From Excel",
    "nav.library": "Library", "nav.now": "Now playing", "nav.sync": "Phone sync", "nav.settings": "Settings",
    "now.empty": "Nothing playing", "now.emptySub": "Pick a playlist in your library to start the music.",
    "now.openLib": "Open library", "now.queue": "Queue", "now.count": "{n} / {total}",
    "now.from": "From “{pl}”", "now.open": "Show Now playing",
    "now.play": "Play / pause", "now.prev": "Previous", "now.next": "Next", "now.mute": "Mute",
    "now.shuffle": "Shuffle", "now.repeat": "Repeat",
    "now.repeat.off": "Repeat off", "now.repeat.all": "Repeat queue", "now.repeat.one": "Repeat this track",
    "now.keys": "Space: play/pause · ← →: 5 seconds · Ctrl + ← →: previous/next track · M: mute",
    "lib.search": "Search a title, artist or album", "lib.results": "{n} result(s)",
    "lib.noResult": "No matching track.", "lib.shuffle": "Shuffle", "lib.duration": "{m} min",
    "side.server": "Wi-Fi server running",
    "home.kicker": "Welcome",
    "home.title": "Your playlists, <span class=\"grad\">wherever you go</span>",
    "home.lead": "Add a playlist from a link or an Excel file, listen to it here, then send it to your phone.",
    "home.c1.t": "Add from a link", "home.c1.d": "Spotify, Deezer, Apple Music, SoundCloud or YouTube: paste the link, the app does the rest.",
    "home.c2.t": "From an Excel file", "home.c2.d": "Drop your file: titles are searched and downloaded in order.",
    "home.c3.t": "Send to your phone", "home.c3.d": "The Android app finds your computer on its own, on the same Wi-Fi.",
    "home.recent": "Recent activity", "home.empty": "No activity yet. Add your first playlist!",
    "add.kicker": "Add a playlist", "add.title": "Paste a playlist link",
    "add.lead": "The service is detected automatically. Then choose MP3 files or a playlist on your YouTube account.",
    "add.ph": "https://open.spotify.com/playlist/…", "add.paste": "Paste",
    "add.dest": "Destination", "add.dest.mp3": "MP3 files", "add.dest.yt": "YouTube playlist",
    "add.name": "Playlist name", "add.name.ph": "Leave empty to keep the original name",
    "add.start": "Start", "add.help": "Where do I find the link?",
    "add.unknown": "Link not recognised. Supported: Spotify, Deezer, Apple Music, SoundCloud, YouTube.",
    "add.found": "{svc} detected",
    "job.stop": "Stop", "job.log": "Detailed log", "job.retry": "Retry missing tracks",
    "job.openFolder": "Open folder", "job.openYt": "View on YouTube", "job.reading": "Reading the playlist…",
    "job.lessMin": "less than a minute", "job.mins": "{n} min",
    "job.st.done": "Done:", "job.st.stopped": "Stopped:", "job.st.error": "Error:", "job.st.quota": "YouTube quota reached:",
    "job.st.running": "", "job.st.preparing": "",
    "xl.name.ph": "Required: name of the folder created",
    "yt.connected": "Account connected: YouTube imports are ready.", "yt.reconnect": "Switch account",
    "yt.browser": "Finish signing in in your browser.",
    "yt.willLogin": "A Google sign-in page will open in your browser.",
    "job.stats": "{done} / {total} tracks · {fail} not found · about {eta} left",
    "job.doneStats": "{done} tracks downloaded · {fail} not found",
    "job.sub": "{svc} → {dest}", "job.finished": "Done!",
    "xl.kicker": "From Excel", "xl.title": "Download a list from Excel",
    "xl.lead": "Each row of the chosen column is searched on YouTube Music and downloaded as MP3, in file order.",
    "xl.drop": "Drop your Excel file here", "xl.drop.sub": "or click to choose it (.xlsx)",
    "xl.sheet": "Sheet", "xl.col": "Title column", "xl.row": "First row", "xl.start": "Download",
    "lib.kicker": "Library", "lib.title": "Your playlists",
    "lib.lead": "{n} playlist(s) · {t} tracks · in {dir}",
    "lib.empty": "No playlist downloaded yet.",
    "lib.tracks": "{n} tracks · {size}", "lib.play": "Play all", "lib.delete": "Delete",
    "lib.confirm": "Delete the playlist “{name}” and its files?", "lib.deleted": "Playlist deleted",
    "sync.kicker": "Phone sync", "sync.title": "Send your playlists to Android",
    "sync.lead": "Your phone and computer must be on the same Wi-Fi network. Nothing goes through the Internet.",
    "sync.ready": "Ready for your phone", "sync.addr": "This computer’s address", "sync.copy": "Copy address",
    "sync.s1": "Open the Android app and go to “Desktop sync”.",
    "sync.s2": "Tap “Detect automatically” (or type the address above).",
    "sync.s3": "Pick the playlists to copy, then “Sync”.",
    "sync.qr": "No app? Scan the QR code with your camera to listen in the phone’s browser.",
    "sync.pc": "Computer", "sync.phone": "Phone", "sync.copied": "Address copied",
    "set.kicker": "Settings", "set.title": "Preferences",
    "set.lang": "Language", "set.lang.sub": "Interface language.",
    "set.theme": "Theme", "set.theme.sub": "Dark like the website, or light.", "set.dark": "Dark", "set.light": "Light",
    "set.folder": "Music folder", "set.open": "Open",
    "set.yt": "YouTube account", "set.yt.sub": "Needed to create YouTube playlists.", "set.yt.btn": "Sign in",
    "set.legal": "Only use content you own or are allowed to download. Respecting copyright and platform terms is each user’s responsibility.",
    "help.title": "Where do I find a playlist link?",
    "help.s1": "Open the playlist in the service’s app or website.",
    "help.s2": "Tap <strong>Share</strong> then <strong>Copy link</strong>.",
    "help.s3": "The playlist must be <strong>public</strong>. Example: <code>open.spotify.com/playlist/…</code>",
    "help.ok": "Got it",
    "mode.deezer": "Deezer", "mode.spotify": "Spotify", "mode.applemusic": "Apple Music",
    "mode.soundcloud": "SoundCloud", "mode.youtube": "YouTube", "mode.excel": "Excel",
  },
};

const SERVICES = [
  { id: "spotify",    name: "Spotify",     color: "#1DB954", re: /open\.spotify\.com\/(intl-[a-z]+\/)?playlist\//i },
  { id: "deezer",     name: "Deezer",      color: "#A238FF", re: /deezer\.(com|page\.link)\/|link\.deezer\.com/i },
  { id: "applemusic", name: "Apple Music", color: "#FC3C44", re: /music\.apple\.com\/.+\/playlist\//i },
  { id: "soundcloud", name: "SoundCloud",  color: "#FF5500", re: /soundcloud\.com\/.+\/sets\//i },
  { id: "youtube",    name: "YouTube",     color: "#FF0033", re: /(youtube\.com\/(playlist|watch)\?.*list=|youtu\.be\/.*list=)/i },
];

const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const store = {
  get(k, d) { try { return localStorage.getItem(k) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch {} },
};

let lang = store.get("lang", "fr");
const t = (key, vars = {}) => (I18N[lang][key] ?? key).replace(/\{(\w+)\}/g, (_, v) => vars[v] ?? "");
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

function applyI18n() {
  document.documentElement.lang = lang;
  $$("[data-i18n]").forEach(el => { el.textContent = t(el.dataset.i18n); });
  $$("[data-i18n-html]").forEach(el => { el.innerHTML = t(el.dataset.i18nHtml); });
  $$("[data-i18n-ph]").forEach(el => { el.placeholder = t(el.dataset.i18nPh); });
  $$("[data-i18n-title]").forEach(el => { el.title = t(el.dataset.i18nTitle); el.setAttribute("aria-label", el.title); });
  $$("#lang-switch button").forEach(b => b.classList.toggle("on", b.dataset.lang === lang));
  detect();
  renderHistory();
  if (typeof playerReady !== "undefined") { renderLibrary(); renderNow(); }
}

function toast(msg) {
  const el = $("#toast");
  el.textContent = msg; el.classList.add("show");
  clearTimeout(toast.timer); toast.timer = setTimeout(() => el.classList.remove("show"), 2200);
}

// ── Navigation ──────────────────────────────────────────────────────────────
function go(view) {
  $$(".nav-item").forEach(b => b.classList.toggle("active", b.dataset.view === view));
  $$(".view").forEach(v => v.classList.toggle("active", v.id === `view-${view}`));
  $("#main").scrollTop = 0;
  if (view === "library") loadLibrary();
  if (view === "home") loadHistory();
  if (view === "now") renderNow();
}
$$(".nav-item").forEach(b => b.addEventListener("click", () => go(b.dataset.view)));
$$("[data-go]").forEach(b => b.addEventListener("click", () => go(b.dataset.go)));

// ── Thème ───────────────────────────────────────────────────────────────────
function setTheme(name) {
  document.documentElement.dataset.theme = name;
  store.set("theme", name);
  $$("#theme-switch button").forEach(b => b.classList.toggle("on", b.dataset.theme === name));
}
$$("#theme-switch button").forEach(b => b.addEventListener("click", () => setTheme(b.dataset.theme)));
$$("#lang-switch button").forEach(b => b.addEventListener("click", () => { lang = b.dataset.lang; store.set("lang", lang); applyI18n(); }));

// ── Historique ──────────────────────────────────────────────────────────────
let histItems = [];
async function loadHistory() {
  try { histItems = await (await fetch("/api/history")).json(); } catch { histItems = []; }
  renderHistory();
}
function renderHistory() {
  const el = $("#history");
  if (!histItems.length) { el.innerHTML = `<div class="empty">${t("home.empty")}</div>`; return; }
  el.innerHTML = histItems.slice(0, 6).map(h => {
    const svc = SERVICES.find(s => s.id === h.mode);
    return `<div class="row">
      <span class="svc" style="background:${svc ? svc.color : "var(--silver)"}"></span>
      <div class="grow"><div class="title">${esc(h.name || "")}</div>
      <div class="sub">${esc(t("mode." + h.mode))} · ${esc(h.count ?? "?")} titres</div></div>
      <span class="pill">${esc(h.date || "")}</span></div>`;
  }).join("");
}

// ── Ajout par lien ──────────────────────────────────────────────────────────
let detected = null;
function detect() {
  const v = $("#link").value.trim();
  detected = v ? SERVICES.find(s => s.re.test(v)) || null : null;
  const out = $("#detected");
  if (!v) out.innerHTML = "";
  else if (detected) out.innerHTML = `<span class="svc" style="background:${detected.color}"></span><strong>${t("add.found", { svc: detected.name })}</strong>`;
  else out.innerHTML = `<span class="muted">${t("add.unknown")}</span>`;
  $("#dest-wrap").hidden = !detected;
  // Une playlist YouTube se télécharge en MP3 ; l'import YouTube n'a de sens que depuis un autre service.
  const yt = $('#dest button[data-dest="youtube"]');
  yt.hidden = detected?.id === "youtube";
  if (yt.hidden) setDest("mp3");
}
let dest = "mp3";
function setDest(d) { dest = d; $$("#dest button").forEach(b => b.classList.toggle("on", b.dataset.dest === d)); }
$$("#dest button").forEach(b => b.addEventListener("click", () => setDest(b.dataset.dest)));
$("#link").addEventListener("input", detect);
$("#paste").addEventListener("click", async () => {
  try { $("#link").value = (await navigator.clipboard.readText()).trim(); detect(); } catch {}
});

// ── Tâche en cours (téléchargement ou import YouTube) ──────────────────────
const ICO = {
  ok: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg>',
  skip: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg>',
  fail: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>',
  run: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M12 3a9 9 0 1 0 9 9"/></svg>',
};
let job = null, jobView = "add", pollTimer = null, lastRendered = "";

async function api(path, opts = {}) {
  const res = await fetch(path, opts);
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || res.statusText);
  return data;
}
const running = j => !!j && (j.status === "preparing" || j.status === "running");

function fmtEta(j) {
  const doneN = j.ok + j.failed;
  if (!doneN || !j.total) return "…";
  const per = (Date.now() / 1000 - j.started) / doneN;
  const mins = Math.ceil((per * (j.total - doneN)) / 60);
  return mins <= 1 ? t("job.lessMin") : t("job.mins", { n: mins });
}

function renderJob() {
  const card = $("#job");
  if (!job) { card.hidden = true; $("#side-job").hidden = true; updateStartButtons(); return; }
  // La carte suit l'écran d'où la tâche a été lancée (lien ou Excel).
  const host = $(`#view-${jobView}`);
  if (card.parentElement !== host) host.appendChild(card);
  card.hidden = false;

  const doneN = job.ok + job.failed;
  const pct = job.total ? Math.round((doneN / job.total) * 100) : 0;
  const destLabel = t(job.kind === "mp3" ? "add.dest.mp3" : "add.dest.yt");
  $("#job-title").textContent = job.name || t("job.reading");
  $("#job-sub").textContent = t("job.sub", { svc: job.service_name, dest: destLabel });
  $("#job-bar").style.width = `${job.status === "preparing" ? 4 : pct}%`;
  $("#job-stats").textContent =
    job.status === "preparing" ? t("job.reading")
    : running(job) ? t("job.stats", { done: doneN, total: job.total, fail: job.failed, eta: fmtEta(job) })
    : t("job.doneStats", { done: job.ok, fail: job.failed });

  const msg = $("#job-msg");
  const finished = !running(job);
  msg.hidden = !(finished && (job.message || job.status === "error"));
  msg.className = `notice ${job.status === "error" || job.status === "quota" ? "error" : ""}`;
  msg.innerHTML = `<strong>${esc(t("job.st." + job.status))}</strong> ${esc(job.message || "")}`;

  $("#stop").hidden = finished;
  $("#job-retry").hidden = !job.can_retry;
  const open = $("#job-open");
  open.hidden = !(finished && job.folder);
  open.textContent = t(job.kind === "mp3" ? "job.openFolder" : "job.openYt");

  // Liste des titres : on ne la reconstruit que si elle a changé.
  const sig = job.tracks.map(tr => tr.state + tr.note).join("|");
  if (sig !== lastRendered) {
    lastRendered = sig;
    $("#job-tracks").innerHTML = job.tracks.map((tr, k) => `<div class="row track ${tr.state === "run" ? "current" : ""}">
      <span class="track-state ${tr.state}">${ICO[tr.state] || k + 1}</span>
      <div class="grow"><div class="title">${esc(tr.label)}</div></div>
      ${tr.note ? `<span class="note">${esc(tr.note)}</span>` : ""}</div>`).join("");
    const cur = $("#job-tracks .current");
    if (cur) cur.scrollIntoView({ block: "nearest" });
  }
  $("#job-log").textContent = job.log.join("\n");

  const side = $("#side-job");
  side.hidden = !running(job);
  $("#side-job-name").textContent = job.name || t("job.reading");
  $("#side-job-pct").textContent = `${pct}%`;
  $("#side-job-bar").style.width = `${pct}%`;
  updateStartButtons();
}

// Petit son de fin de traitement (deux notes douces).
function chime() {
  try {
    const ctx = new AudioContext();
    [[660, 0], [880, 0.16]].forEach(([freq, at]) => {
      const osc = ctx.createOscillator(), gain = ctx.createGain();
      osc.frequency.value = freq; osc.type = "sine";
      gain.gain.setValueAtTime(0.0001, ctx.currentTime + at);
      gain.gain.exponentialRampToValueAtTime(0.18, ctx.currentTime + at + 0.02);
      gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + at + 0.45);
      osc.connect(gain).connect(ctx.destination);
      osc.start(ctx.currentTime + at); osc.stop(ctx.currentTime + at + 0.5);
    });
  } catch {}
}

async function poll() {
  clearTimeout(pollTimer);
  if (!job) return;
  const wasRunning = running(job);
  try { job = await api(`/api/jobs/${job.id}`); } catch { /* serveur occupé : on réessaie */ }
  renderJob();
  if (running(job)) pollTimer = setTimeout(poll, 700);
  else {
    loadHistory();
    if (job.kind === "mp3") loadLibrary();
    if (wasRunning) chime();
  }
}

async function startJob(request, view) {
  try {
    job = await request();
    jobView = view; lastRendered = "";
    renderJob(); poll();
  } catch (e) { toast(e.message); }
}

$("#start").addEventListener("click", () => {
  if (dest === "youtube" && !ytConnected) toast(t("yt.willLogin"));
  startJob(() => api("/api/jobs", {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url: $("#link").value.trim(), dest, name: $("#pl-name").value.trim() }),
  }), "add");
});
$("#stop").addEventListener("click", () => job && api(`/api/jobs/${job.id}/stop`, { method: "POST" }).catch(e => toast(e.message)));
$("#job-retry").addEventListener("click", () => startJob(() => api(`/api/jobs/${job.id}/retry`, { method: "POST" }), jobView));
$("#job-open").addEventListener("click", () => {
  // Le nom du dossier peut différer du nom affiché (caractères interdits retirés).
  openTarget(job.kind === "mp3" ? job.folder.split(/[\\/]/).pop() : job.folder);
});
$("#side-job").addEventListener("click", () => go(jobView));

async function openTarget(target = "") {
  try {
    await api("/api/open", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ target }) });
  } catch (e) { toast(e.message); }
}

// ── Aide ────────────────────────────────────────────────────────────────────
$$("[data-help]").forEach(b => b.addEventListener("click", () => $("#modal").classList.add("open")));
$("#modal-close").addEventListener("click", () => $("#modal").classList.remove("open"));
$("#modal").addEventListener("click", e => { if (e.target.id === "modal") $("#modal").classList.remove("open"); });
document.addEventListener("keydown", e => { if (e.key === "Escape") $("#modal").classList.remove("open"); });

// ── Excel ───────────────────────────────────────────────────────────────────
let xlData = null;
const drop = $("#drop");
async function loadExcel(file) {
  if (!file) return;
  $("#drop-title").textContent = file.name;
  $("#drop-sub").textContent = `${Math.max(1, Math.round(file.size / 1024))} Ko`;
  try {
    xlData = await file.arrayBuffer();
    const sheets = await api("/api/excel/sheets", { method: "POST", body: xlData });
    const sel = $("#xl-sheet");
    sel.innerHTML = sheets.map(s => `<option>${esc(s)}</option>`).join("");
    // Feuille « Deezer » par défaut si elle existe, comme l'ancienne app.
    if (sheets.includes("Deezer")) sel.value = "Deezer";
    sel.disabled = false;
    if (!$("#xl-name").value) $("#xl-name").value = file.name.replace(/\.xls[xm]?$/i, "");
  } catch (e) {
    xlData = null; $("#xl-sheet").innerHTML = ""; $("#xl-sheet").disabled = true;
    $("#drop-sub").textContent = e.message;
  }
  updateStartButtons();
}
function updateStartButtons() {
  const busy = running(job);
  $("#xl-start").disabled = busy || !xlData || !$("#xl-name").value.trim();
  $("#start").disabled = busy;
}
drop.addEventListener("click", () => $("#xl-file").click());
drop.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); $("#xl-file").click(); } });
$("#xl-file").addEventListener("change", e => loadExcel(e.target.files[0]));
["dragenter", "dragover"].forEach(ev => drop.addEventListener(ev, e => { e.preventDefault(); drop.classList.add("over"); }));
["dragleave", "drop"].forEach(ev => drop.addEventListener(ev, e => { e.preventDefault(); drop.classList.remove("over"); }));
drop.addEventListener("drop", e => loadExcel(e.dataTransfer.files[0]));
$("#xl-name").addEventListener("input", updateStartButtons);
$("#xl-start").addEventListener("click", () => {
  const q = new URLSearchParams({
    sheet: $("#xl-sheet").value, column: $("#xl-col").value.trim() || "E",
    first_row: parseInt($("#xl-row").value, 10) || 1, name: $("#xl-name").value.trim(),
  });
  startJob(() => api(`/api/jobs/excel?${q}`, { method: "POST", body: xlData }), "excel");
});

// ── Compte YouTube & dossier ────────────────────────────────────────────────
let ytConnected = false;
async function loadYtStatus() {
  try { ytConnected = (await api("/api/youtube/status")).connected; } catch {}
  $("#yt-status").textContent = t(ytConnected ? "yt.connected" : "set.yt.sub");
  $("#yt-login").textContent = t(ytConnected ? "yt.reconnect" : "set.yt.btn");
}
$("#yt-login").addEventListener("click", async () => {
  try {
    await api("/api/youtube/login", { method: "POST" });
    toast(t("yt.browser"));
    // La connexion se termine dans le navigateur : on vérifie régulièrement.
    let n = 0;
    const check = setInterval(async () => {
      await loadYtStatus();
      if (ytConnected || ++n > 60) clearInterval(check);
    }, 3000);
  } catch (e) { toast(e.message); }
});
$("#open-music").addEventListener("click", () => openTarget(""));

// ── Bibliothèque & lecteur ──────────────────────────────────────────────────
let library = [], current = null, queue = [], info = { music_dir: "" };
const fmtSize = b => b > 1e9 ? `${(b / 1e9).toFixed(1)} Go` : `${Math.round(b / 1e6)} Mo`;
const fmtTime = s => isFinite(s) ? `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}` : "0:00";
const cleanName = n => n.replace(/^\d+\s*-\s*/, "");

async function loadLibrary() {
  try { library = await (await fetch("/api/library")).json(); } catch { library = []; }
  if (!current || !library.find(p => p.name === current)) current = library[0]?.name ?? null;
  renderLibrary();
}
function trackRow(tr, k, attrs) {
  const playing = sameTrack(tr, nowTrack());
  return `<div class="row track ${playing ? "playing" : ""}" ${attrs}>
    <span class="num">${k + 1}</span><span class="eq"><i></i><i></i><i></i></span>
    <span class="cover">${artHtml(tr)}</span>
    <div class="grow"><div class="title">${esc(trackTitle(tr))}</div><div class="sub artist">${esc(tr.artist || "")}</div></div>
    <span class="dur">${tr.duration ? fmtTime(tr.duration) : fmtSize(tr.size)}</span></div>`;
}

function renderLibrary() {
  const total = library.reduce((n, p) => n + p.tracks.length, 0);
  $("#lib-lead").textContent = t("lib.lead", { n: library.length, t: total, dir: info.music_dir });
  if (!library.length) {
    $("#pl-list").innerHTML = ""; $("#pl-detail").innerHTML = `<div class="empty">${t("lib.empty")}</div>`; return;
  }
  const q = $("#lib-q").value.trim().toLowerCase();
  $("#pl-list").innerHTML = library.map(p => `<button class="pl ${!q && p.name === current ? "active" : ""}" data-pl="${esc(p.name)}">
      <span class="cover">${artHtml({ ...p.tracks.find(x => x.cover) || p.tracks[0], pl: p.name })}</span>
      <span style="min-width:0"><span class="title" style="display:block;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${esc(p.name)}</span>
      <span class="sub muted" style="font-size:13px">${t("lib.tracks", { n: p.tracks.length, size: fmtSize(p.tracks.reduce((s, x) => s + x.size, 0)) })}</span></span></button>`).join("");
  $$("#pl-list .pl").forEach(b => b.addEventListener("click", () => { current = b.dataset.pl; $("#lib-q").value = ""; renderLibrary(); }));

  // Recherche dans toute la bibliothèque (titre, artiste, album, playlist)
  if (q) {
    const hits = library.flatMap(p => p.tracks.map(tr => ({ ...tr, pl: p.name })))
      .filter(tr => [trackTitle(tr), tr.artist, tr.album, tr.pl].some(v => v && v.toLowerCase().includes(q)));
    $("#pl-detail").innerHTML = `<div class="card"><h2>${t("lib.results", { n: hits.length })}</h2>
      ${hits.length ? `<div class="list">${hits.map((tr, k) => trackRow(tr, k, `data-k="${k}"`)).join("")}</div>`
                    : `<div class="empty">${t("lib.noResult")}</div>`}</div>`;
    $$("#pl-detail .track").forEach(r => r.addEventListener("click", () => playList(hits, +r.dataset.k)));
    return;
  }

  const pl = library.find(p => p.name === current);
  const tracks = pl.tracks.map(tr => ({ ...tr, pl: pl.name }));
  const dur = tracks.reduce((s, x) => s + (x.duration || 0), 0);
  $("#pl-detail").innerHTML = `<div class="card">
    <div class="pl-head">
      <div class="cover big">${artHtml(tracks.find(x => x.cover) || tracks[0])}</div>
      <div><p class="kicker" style="margin:0">Playlist</p><h2>${esc(pl.name)}</h2>
        <div class="muted" style="font-size:14px">${t("lib.tracks", { n: pl.tracks.length, size: dur ? t("lib.duration", { m: Math.round(dur / 60) }) : fmtSize(pl.tracks.reduce((s, x) => s + x.size, 0)) })}</div>
        <div class="pl-actions"><button class="btn btn-primary btn-sm" id="play-all"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>${t("lib.play")}</button>
        <button class="btn btn-ghost btn-sm" id="shuffle-all">${t("lib.shuffle")}</button>
        <button class="btn btn-danger btn-sm" id="del-pl">${t("lib.delete")}</button></div></div>
    </div>
    <div class="list">${tracks.map((tr, k) => trackRow(tr, k, `data-k="${k}"`)).join("")}</div></div>`;
  $("#play-all").addEventListener("click", () => { if (shuffle) toggleShuffle(); playFrom(pl, 0); });
  $("#shuffle-all").addEventListener("click", () => {
    if (!shuffle) { shuffle = true; store.set("shuffle", "1"); }
    playFrom(pl, Math.floor(Math.random() * pl.tracks.length));
  });
  $("#del-pl").addEventListener("click", async () => {
    if (!confirm(t("lib.confirm", { name: pl.name }))) return;
    await fetch(`/api/library/${encodeURIComponent(pl.name)}`, { method: "DELETE" });
    toast(t("lib.deleted")); loadLibrary();
  });
  $$("#pl-detail .track").forEach(r => r.addEventListener("click", () => playFrom(pl, +r.dataset.k)));
}
$("#lib-q").addEventListener("input", () => renderLibrary());

// ── Lecteur ─────────────────────────────────────────────────────────────────
// queue : titres de la file ; order : ordre de lecture (mélangé ou non) ; pos : position dans order.
const audio = $("#audio");
const NOTE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>';
const REPEAT_ICO = {
  off: '<path d="M17 1l4 4-4 4"/><path d="M3 11V9a4 4 0 0 1 4-4h14M7 23l-4-4 4-4"/><path d="M21 13v2a4 4 0 0 1-4 4H3"/>',
  one: '<path d="M17 1l4 4-4 4"/><path d="M3 11V9a4 4 0 0 1 4-4h14M7 23l-4-4 4-4"/><path d="M21 13v2a4 4 0 0 1-4 4H3"/><path d="M11 10h1v5"/>',
};
let order = [], pos = -1;
let shuffle = store.get("shuffle", "0") === "1";
let repeat = store.get("repeat", "off");          // off | all | one
let lastVolume = +store.get("volume", "80");

const trackTitle = tr => tr.title || cleanName(tr.name);
const coverUrl = tr => tr.cover ? `/api/cover/${encodeURIComponent(tr.pl)}/${encodeURIComponent(tr.file)}` : null;
const nowTrack = () => queue[order[pos]];
const sameTrack = (a, b) => a && b && a.pl === b.pl && a.file === b.file;
function artHtml(tr) {
  const url = tr && coverUrl(tr);
  return NOTE_SVG + (url ? `<img src="${url}" alt="" onerror="this.remove()">` : "");
}

function playList(tracks, k) {
  queue = tracks;
  order = queue.map((_, i) => i);
  if (shuffle) shuffleOrder(k); else pos = k;
  playCurrent();
}
function playFrom(pl, k) { playList(pl.tracks.map(tr => ({ ...tr, pl: pl.name })), k); }

function shuffleOrder(startIndex) {
  const rest = queue.map((_, i) => i).filter(i => i !== startIndex);
  for (let i = rest.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [rest[i], rest[j]] = [rest[j], rest[i]]; }
  order = [startIndex, ...rest]; pos = 0;
}

function playCurrent() {
  const tr = nowTrack(); if (!tr) return;
  audio.src = `/music/${encodeURIComponent(tr.pl)}/${encodeURIComponent(tr.file)}`;
  audio.play().catch(() => {});
  $("#player").classList.remove("hidden");
  renderNow();
  renderLibrary();
  updateMediaSession(tr);
}

function step(dir) {
  if (!queue.length) return;
  if (dir < 0 && audio.currentTime > 3) { audio.currentTime = 0; return; }
  let next = pos + dir;
  if (next >= order.length) { if (repeat !== "all") return; if (shuffle) shuffleOrder(order[0]); next = 0; }
  if (next < 0) next = repeat === "all" ? order.length - 1 : 0;
  pos = next; playCurrent();
}
function togglePlay() { if (!queue.length) return; audio.paused ? audio.play() : audio.pause(); }
function toggleShuffle() {
  shuffle = !shuffle; store.set("shuffle", shuffle ? "1" : "0");
  const cur = order[pos];
  if (shuffle && cur !== undefined) shuffleOrder(cur);
  else { order = queue.map((_, i) => i); if (cur !== undefined) pos = cur; }
  renderNow();
}
function cycleRepeat() {
  repeat = { off: "all", all: "one", one: "off" }[repeat];
  store.set("repeat", repeat);
  renderNow();
  toast(t(`now.repeat.${repeat}`));
}
function setVolume(v) {
  v = Math.max(0, Math.min(100, v));
  audio.volume = v / 100; audio.muted = false;
  if (v > 0) { lastVolume = v; store.set("volume", String(v)); }
  $$("[data-vol]").forEach(el => { el.value = v; });
  renderVolIcon();
}
function toggleMute() {
  audio.muted = !audio.muted;
  $$("[data-vol]").forEach(el => { el.value = audio.muted ? 0 : lastVolume; });
  renderVolIcon();
}
function renderVolIcon() {
  const off = audio.muted || audio.volume === 0;
  $$("[data-vol-ico]").forEach(el => {
    el.innerHTML = off ? '<path d="M11 5 6 9H2v6h4l5 4zM22 9l-6 6M16 9l6 6"/>'
                       : '<path d="M11 5 6 9H2v6h4l5 4zM15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/>';
  });
}

// Affichage : barre du bas + écran « En lecture »
let lastArtKey = "";
function renderNow() {
  const tr = nowTrack();
  $("#now-empty").hidden = !!tr;
  $("#now-full").hidden = !tr;
  $$("[data-act=shuffle]").forEach(b => b.classList.toggle("on", shuffle));
  $$("[data-act=repeat]").forEach(b => b.classList.toggle("on", repeat !== "off"));
  $$("[data-repeat-ico]").forEach(el => { el.innerHTML = REPEAT_ICO[repeat === "one" ? "one" : "off"]; });
  if (!tr) return;

  $$("[data-np=title]").forEach(el => { el.textContent = trackTitle(tr); el.title = trackTitle(tr); });
  $$("[data-np=artist]").forEach(el => { el.textContent = tr.artist || tr.pl; });
  $$("[data-np=from]").forEach(el => { el.textContent = t("now.from", { pl: tr.pl }); });
  const key = `${tr.pl}/${tr.file}`;
  if (key !== lastArtKey) {
    lastArtKey = key;
    $$("[data-art]").forEach(el => { el.innerHTML = artHtml(tr); });
    const url = coverUrl(tr), bd = $("[data-backdrop]");
    bd.style.backgroundImage = url ? `url("${url}")` : "var(--grad)";
    bd.classList.add("on");
  }

  // File d'attente : le titre en cours puis les suivants, dans l'ordre de lecture.
  $("#queue-count").textContent = t("now.count", { n: pos + 1, total: order.length });
  $("#queue").innerHTML = order.map((qi, k) => {
    const q = queue[qi];
    return `<div class="row track ${k === pos ? "playing" : ""} ${k < pos ? "past" : ""}" data-pos="${k}">
      <span class="cover">${artHtml(q)}</span>
      <div class="grow"><div class="title">${esc(trackTitle(q))}</div><div class="sub artist">${esc(q.artist || q.pl)}</div></div>
      <span class="dur">${q.duration ? fmtTime(q.duration) : ""}</span></div>`;
  }).join("");
  $$("#queue .row").forEach(r => r.addEventListener("click", () => { pos = +r.dataset.pos; playCurrent(); }));
  const cur = $("#queue .row.playing");
  if (cur && $("#view-now").classList.contains("active")) cur.scrollIntoView({ block: "nearest" });
}

function updateMediaSession(tr) {
  if (!("mediaSession" in navigator)) return;
  const url = coverUrl(tr);
  navigator.mediaSession.metadata = new MediaMetadata({
    title: trackTitle(tr), artist: tr.artist || "", album: tr.album || tr.pl,
    artwork: url ? [{ src: url, sizes: "720x720", type: "image/jpeg" }] : [],
  });
}
if ("mediaSession" in navigator) {
  // Touches multimédia du clavier et contrôles de Windows.
  const ms = navigator.mediaSession;
  ms.setActionHandler("play", () => audio.play());
  ms.setActionHandler("pause", () => audio.pause());
  ms.setActionHandler("previoustrack", () => step(-1));
  ms.setActionHandler("nexttrack", () => step(1));
  try { ms.setActionHandler("seekto", d => { audio.currentTime = d.seekTime; }); } catch {}
}

// Contrôles (présents à la fois dans la barre du bas et dans l'écran « En lecture »)
const ACTIONS = { play: togglePlay, prev: () => step(-1), next: () => step(1), shuffle: toggleShuffle, repeat: cycleRepeat, mute: toggleMute };
$$("[data-act]").forEach(b => b.addEventListener("click", () => ACTIONS[b.dataset.act]()));
$$("[data-seek]").forEach(el => el.addEventListener("input", e => {
  if (audio.duration) audio.currentTime = (e.target.value / 1000) * audio.duration;
}));
$$("[data-vol]").forEach(el => el.addEventListener("input", e => setVolume(+e.target.value)));
$("#open-now").addEventListener("click", () => go("now"));
$("#expand-now").addEventListener("click", () => go("now"));

const setPlaying = playing => {
  document.body.classList.toggle("playing", playing);
  $$("[data-play-ico]").forEach(el => {
    el.innerHTML = playing ? '<path d="M7 5h4v14H7zM13 5h4v14h-4z"/>' : '<path d="M8 5v14l11-7z"/>';
  });
};
audio.addEventListener("play", () => setPlaying(true));
audio.addEventListener("pause", () => setPlaying(false));
audio.addEventListener("ended", () => {
  if (repeat === "one") { audio.currentTime = 0; audio.play(); return; }
  if (pos < order.length - 1 || repeat === "all") step(1);
});
audio.addEventListener("timeupdate", () => {
  $$("[data-np=cur]").forEach(el => { el.textContent = fmtTime(audio.currentTime); });
  $$("[data-np=dur]").forEach(el => { el.textContent = fmtTime(audio.duration); });
  if (audio.duration) $$("[data-seek]").forEach(el => { el.value = (audio.currentTime / audio.duration) * 1000; });
});

// Raccourcis : Espace (lecture/pause), ← → (±5 s), Ctrl+← → (titre précédent/suivant), M (muet)
document.addEventListener("keydown", e => {
  if (e.target.closest("input, textarea, select") || $("#modal").classList.contains("open") || !queue.length) return;
  if (e.code === "Space" && e.target.closest("button")) return; // le bouton gère déjà Espace
  if (e.code === "Space") { e.preventDefault(); togglePlay(); }
  else if (e.key === "ArrowRight") { e.preventDefault(); e.ctrlKey ? step(1) : (audio.currentTime = Math.min(audio.duration || 0, audio.currentTime + 5)); }
  else if (e.key === "ArrowLeft") { e.preventDefault(); e.ctrlKey ? step(-1) : (audio.currentTime = Math.max(0, audio.currentTime - 5)); }
  else if (e.key.toLowerCase() === "m") toggleMute();
});

setVolume(lastVolume);
var playerReady = true;
renderNow();

// ── Synchro & infos ─────────────────────────────────────────────────────────
async function loadInfo() {
  try { info = await (await fetch("/api/info")).json(); } catch {}
  $("#addr").textContent = info.ip ? `${info.ip}:${info.port}` : "—";
  $("#music-dir").textContent = info.music_dir || "—";
  renderLibrary();
}
$("#copy-addr").addEventListener("click", async () => {
  try { await navigator.clipboard.writeText(`http://${$("#addr").textContent}`); toast(t("sync.copied")); } catch {}
});

// ── Démarrage ───────────────────────────────────────────────────────────────
setTheme(store.get("theme", "dark"));
applyI18n();
loadInfo();
loadHistory();
loadLibrary();
loadYtStatus();
// Si une tâche tourne déjà (fenêtre rechargée), on reprend son suivi.
api("/api/jobs/current").then(j => {
  if (j) { job = j; jobView = j.service === "excel" ? "excel" : "add"; renderJob(); poll(); }
}).catch(() => {});

// Ouverture directe d'un écran : app/?view=library (pratique pour les tests).
const params = new URLSearchParams(location.search);
if (params.get("view")) go(params.get("view"));
if (params.get("link")) { $("#link").value = params.get("link"); detect(); }
// Lance la première playlist (utile pour tester l’écran En lecture).
if (params.get("play")) setTimeout(() => {
  const pl = library.find(p => p.name === params.get("play")) || library[0];
  if (pl) { playFrom(pl, 0); go("now"); }
}, 1500);
