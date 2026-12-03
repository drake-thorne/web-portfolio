// "Trace": how this page reached the visitor, timed by their own browser.
// Stage timings come from the Navigation Timing API; the last hop is a live
// round-trip to this site. Plays once when it scrolls into view.
(function () {
    const root = document.querySelector('.trace');
    if (!root) return;

    const hops = [...root.querySelectorAll('.trace-hops li')];
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    const fmt = ms => (ms < 1 ? '<1 ms' : Math.round(ms) + ' ms');

    function stageTimings() {
        const nav = performance.getEntriesByType && performance.getEntriesByType('navigation')[0];
        if (!nav) return {};
        const dns = nav.domainLookupEnd - nav.domainLookupStart;
        const tlsStart = nav.secureConnectionStart > 0 ? nav.secureConnectionStart : 0;
        const tcp = (tlsStart || nav.connectEnd) - nav.connectStart;
        const tls = tlsStart ? nav.connectEnd - tlsStart : null;
        const ttfb = nav.responseStart - nav.requestStart;
        return {
            dns: dns > 0 ? fmt(dns) : 'cached',
            tcp: tcp > 0 ? fmt(tcp) : 'reused',
            tls: tls === null ? (location.protocol === 'https:' ? 'reused' : 'none') : fmt(tls),
            ttfb: ttfb > 0 ? fmt(ttfb) : '—',
        };
    }

    async function ping() {
        // Best of three small HEAD requests that skip the cache.
        let best = Infinity;
        for (let i = 0; i < 3; i++) {
            const t0 = performance.now();
            try {
                await fetch('/?trace=' + Date.now() + i, { method: 'HEAD', cache: 'no-store' });
            } catch (e) {
                return null;
            }
            best = Math.min(best, performance.now() - t0);
        }
        return best;
    }

    function setValue(hop, text) {
        const el = hop.querySelector('.hop-ms');
        if (el && text) el.textContent = text;
    }

    let played = false;
    async function play() {
        if (played) return;
        played = true;

        const pingPromise = ping();
        const values = stageTimings();
        root.classList.add('is-running');

        const step = reduceMotion ? 0 : 320;
        const wait = ms => new Promise(r => setTimeout(r, ms));

        for (const hop of hops) {
            const key = hop.dataset.hop;
            if (key === 'host') {
                const rtt = await pingPromise;
                setValue(hop, rtt === null ? 'unreachable?' : 'rtt ' + fmt(rtt));
            } else {
                setValue(hop, values[key]);
            }
            hop.classList.add('is-lit');
            if (step) await wait(step);
        }
        root.classList.add('is-done');
    }

    function arm() {
        if (!('IntersectionObserver' in window)) return play();
        const io = new IntersectionObserver(entries => {
            if (entries.some(e => e.isIntersecting)) {
                io.disconnect();
                setTimeout(play, reduceMotion ? 0 : 500);
            }
        }, { threshold: 0.6 });
        io.observe(root);
    }

    // Navigation timing is only complete after load.
    if (document.readyState === 'complete') arm();
    else window.addEventListener('load', arm, { once: true });
})();
