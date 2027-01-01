// Google Analytics for the Bloop site: which pages people read, where they came from, and who taps through to the
// App Store. Nothing about anyone's health is ever sent: the site has no forms and no log. Ad features are off for
// everyone. Visitors whose clock is set to a European time zone are asked first, and Google isn't loaded at all until
// they say yes. Elsewhere it runs without a banner, and Google's own region setting still keeps analytics cookies off
// for visitors in the EU, the UK and Switzerland. Someone can change their answer on the privacy page. It uses a
// separate GA4 property from the app's, so website visits never mix with app users.
(() => {
  const ID = ""; // The web stream's measurement ID, "G-…". Empty: nothing loads.
  if (!ID) return;

  const KEY = "bloop-analytics"; // "yes" or "no", once someone answers the banner
  const EUROPE = ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IE", "IT", "LV",
    "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE", "IS", "LI", "NO", "GB", "CH",
    "GF", "GP", "MQ", "RE", "YT", "MF", "AX"];
  // The banner, and no Google before a yes, for clocks set to these zones (Europe, its islands and overseas parts).
  const zone = (Intl.DateTimeFormat().resolvedOptions().timeZone || "");
  const european = zone.startsWith("Europe/") || ["Atlantic/Reykjavik", "Atlantic/Canary", "Atlantic/Madeira",
    "Atlantic/Faroe", "Atlantic/Azores", "Asia/Nicosia", "Asia/Famagusta", "Africa/Ceuta", "Arctic/Longyearbyen",
    "America/Cayenne", "America/Guadeloupe", "America/Martinique", "America/Marigot", "Indian/Reunion",
    "Indian/Mayotte"].includes(zone);
  let saved = null;
  try { saved = localStorage.getItem(KEY); } catch (_) { /* private mode: ask every time */ }

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;
  const never = { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied" };
  gtag("consent", "default", { ...never, analytics_storage: "granted" });
  gtag("consent", "default", { ...never, analytics_storage: "denied", region: EUROPE });
  if (saved) gtag("consent", "update", { analytics_storage: saved === "yes" ? "granted" : "denied" });
  gtag("js", new Date());
  gtag("config", ID, { allow_google_signals: false, allow_ad_personalization_signals: false, cookie_prefix: "bloop" });

  let loaded = false;
  function load() {
    if (loaded) return;
    loaded = true;
    const s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
    document.head.appendChild(s);
  }
  if (!european || saved === "yes") load();

  // Which page and which part of it sent someone to the App Store: the section's id, or "footer" / "header".
  document.addEventListener("click", (e) => {
    const a = e.target.closest && e.target.closest('a[href*="apps.apple.com"]');
    if (!a) return;
    const spot = a.closest("section[id], header, footer, nav, aside");
    gtag("event", "app_store_click", {
      link_placement: spot ? (spot.id || spot.tagName.toLowerCase()) : "body",
      link_text: (a.textContent || "").trim().slice(0, 60),
    });
  });


  function answer(yes) {
    try { localStorage.setItem(KEY, yes ? "yes" : "no"); } catch (_) { /* nothing to keep it in */ }
    gtag("consent", "update", { analytics_storage: yes ? "granted" : "denied" });
    if (yes) load();
    const b = document.getElementById("consent");
    if (b) b.remove();
  }

  function banner() {
    if (document.getElementById("consent")) return;
    const b = document.createElement("div");
    b.id = "consent";
    b.className = "consent";
    b.setAttribute("role", "region");
    b.setAttribute("aria-label", "Analytics choice");
    const base = document.querySelector('link[href$="site.css"]').getAttribute("href").replace("assets/site.css", "");
    b.innerHTML =
      '<p>Can we count your visit? Google Analytics tells us which guides help people. No ads, and nothing is sold. ' +
      '<a href="' + base + 'privacy.html#website">More</a></p>' +
      '<div><button type="button" data-a="no">No thanks</button><button type="button" data-a="yes">That\'s fine</button></div>';
    b.addEventListener("click", (e) => {
      const btn = e.target.closest("button");
      if (btn) answer(btn.dataset.a === "yes");
    });
    document.body.appendChild(b);
  }

  // The privacy page's "Change my choice" button.
  window.bloopAnalyticsChoice = () => {
    try { localStorage.removeItem(KEY); } catch (_) { /* nothing kept */ }
    banner();
  };

  if (european && !saved) {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", banner);
    else banner();
  }
})();
