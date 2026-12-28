(function () {
  var P = window.parent, D = P.document;
  if (P.__phn) return;
  P.__phn = true;

  var HURUF = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@!?";

  function fmt(n, d) {
    return n.toLocaleString("id-ID", { minimumFractionDigits: d, maximumFractionDigits: d });
  }

  function hitung(el) {
    if (el.__done) return;
    el.__done = true;
    var akhir = parseFloat(el.getAttribute("data-count"));
    var d = parseInt(el.getAttribute("data-dec") || "0", 10);
    var mulai = null, dur = 1500;
    function langkah(t) {
      if (mulai === null) mulai = t;
      var p = Math.min(1, (t - mulai) / dur);
      var e = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(akhir * e, d);
      if (p < 1) P.requestAnimationFrame(langkah);
    }
    P.requestAnimationFrame(langkah);
  }

  function acak(el) {
    if (el.__done) return;
    el.__done = true;
    var asli = el.getAttribute("data-scramble");
    var total = 22, i = 0;
    var t = P.setInterval(function () {
      i++;
      var tetap = Math.floor((i / total) * asli.length);
      var s = "";
      for (var k = 0; k < asli.length; k++) {
        s += k < tetap || asli[k] === " " ? asli[k] : HURUF[Math.floor(Math.random() * HURUF.length)];
      }
      el.textContent = s;
      if (i >= total) { P.clearInterval(t); el.textContent = asli; }
    }, 32);
  }

  var io = new P.IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      var el = e.target;
      io.unobserve(el);
      el.classList.add("in");
      if (el.hasAttribute("data-count")) hitung(el);
      if (el.hasAttribute("data-scramble")) acak(el);
      el.querySelectorAll("[data-count]").forEach(hitung);
      el.querySelectorAll("[data-scramble]").forEach(acak);
    });
  }, { threshold: 0.12, rootMargin: "0px 0px -5% 0px" });

  function pindai() {
    D.querySelectorAll(".rv, [data-count], [data-scramble]").forEach(function (el) {
      if (el.__obs) return;
      el.__obs = true;
      io.observe(el);
    });
  }

  function daftarKata() {
    var baris = D.querySelectorAll(".wl-row");
    if (!baris.length) return;
    var tengah = P.innerHeight * 0.5, terdekat = null, jarak = 1e9;
    baris.forEach(function (b) {
      var r = b.getBoundingClientRect();
      var j = Math.abs(r.top + r.height / 2 - tengah);
      if (j < jarak) { jarak = j; terdekat = b; }
    });
    if (!terdekat || terdekat.classList.contains("on")) return;
    baris.forEach(function (b) { b.classList.toggle("on", b === terdekat); });
  }

  function navTetap() {
    var nav = D.querySelector(".phn-nav");
    if (!nav) return;
    var hero = D.querySelector(".hero-band");
    var lewat = hero ? hero.getBoundingClientRect().bottom < 30 : true;
    nav.classList.toggle("on", lewat);
    if (!lewat) return;
    var el = D.elementFromPoint(P.innerWidth / 2, nav.offsetHeight + 6);
    var sec = el && el.closest ? el.closest("[data-theme]") : null;
    nav.classList.toggle("dk", !!sec && sec.getAttribute("data-theme") === "dark");
  }

  var tunggu = false;
  function saatScroll() {
    if (tunggu) return;
    tunggu = true;
    P.requestAnimationFrame(function () { tunggu = false; daftarKata(); navTetap(); });
  }
  D.addEventListener("scroll", saatScroll, true);
  P.addEventListener("resize", saatScroll);

  D.addEventListener("mouseover", function (e) {
    var b = e.target.closest ? e.target.closest(".wl-row") : null;
    if (!b || b.classList.contains("on")) return;
    D.querySelectorAll(".wl-row").forEach(function (x) { x.classList.toggle("on", x === b); });
  });

  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest(".tb-pill") : null;
    if (!b) return;
    var box = b.closest(".tabs");
    box.querySelectorAll(".tb-pill").forEach(function (x) { x.classList.toggle("on", x === b); });
    box.querySelectorAll(".tb-pane").forEach(function (p) { p.classList.toggle("on", p.getAttribute("data-k") === b.getAttribute("data-k")); });
  });

  pindai();
  saatScroll();
  P.setInterval(function () { pindai(); saatScroll(); }, 700);
})();
