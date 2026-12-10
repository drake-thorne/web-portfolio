// Contact form: send in the background with a time limit, and never strand
// the visitor on a provider error page. If sending fails or stalls, keep what
// they typed and offer a ready-made email instead.
(function () {
    const form = document.getElementById('contact-form');
    if (!form || !window.fetch) return; // no JS fetch: the plain form post still works

    const status = document.getElementById('form-status');
    const button = form.querySelector('button[type="submit"]');
    const buttonHTML = button.innerHTML;
    const provider = form.dataset.provider;
    const endpoint = form.dataset.endpoint;
    const email = form.dataset.email;
    const TIMEOUT_MS = 15000;

    function setStatus(html, kind) {
        status.innerHTML = html;
        status.className = 'form-status' + (kind ? ' is-' + kind : '');
        status.hidden = !html;
    }

    function setBusy(busy) {
        button.disabled = busy;
        button.innerHTML = busy ? 'Sending&hellip;' : buttonHTML;
        form.setAttribute('aria-busy', String(busy));
    }

    function escapeHTML(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    // A mailto link pre-filled with what they typed, so nothing is lost.
    function fallbackLink(data) {
        const body = `${data.message}\n\n— ${data.name} (${data.email})`;
        const href = `mailto:${email}?subject=${encodeURIComponent('Message from drakethorne.com')}&body=${encodeURIComponent(body)}`;
        return `<a href="${escapeHTML(href)}">email me directly</a>`;
    }

    function payload(data) {
        const extras = {};
        form.querySelectorAll('input[type="hidden"]').forEach(input => { extras[input.name] = input.value; });
        if (provider === 'web3forms') {
            delete extras.redirect; // background send: we handle the redirect ourselves
            return { ...extras, name: data.name, email: data.email, message: data.message };
        }
        // FormSubmit's AJAX endpoint has no captcha and ignores _next.
        delete extras._captcha;
        delete extras._next;
        return { ...extras, name: data.name, email: data.email, message: data.message };
    }

    function isSpam() {
        const trap = form.querySelector('[name="botcheck"], [name="_honey"]');
        return trap && (trap.type === 'checkbox' ? trap.checked : trap.value !== '');
    }

    form.addEventListener('submit', async event => {
        event.preventDefault();
        if (!form.reportValidity()) return;

        const data = {
            name: form.elements.name.value.trim(),
            email: form.elements.email.value.trim(),
            message: form.elements.message.value.trim(),
        };

        // Bots fill the hidden trap field: pretend it worked, send nothing.
        if (isSpam()) {
            window.location.href = '/thanks';
            return;
        }

        setBusy(true);
        setStatus('', null);

        const controller = new AbortController();
        const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);

        try {
            const res = await fetch(endpoint, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
                body: JSON.stringify(payload(data)),
                signal: controller.signal,
            });
            const result = await res.json().catch(() => ({}));
            const ok = res.ok && (result.success === true || result.success === 'true');
            if (!ok) throw new Error(result.message || `HTTP ${res.status}`);

            window.location.href = '/thanks';
        } catch (err) {
            const reason = err.name === 'AbortError' ? 'The message service took too long to respond' : 'The message service had a problem';
            setStatus(
                `${reason}, so your message wasn't sent. Your text is still here &mdash; try again in a minute, or ${fallbackLink(data)} instead.`,
                'error'
            );
            setBusy(false);
        } finally {
            clearTimeout(timer);
        }
    });
})();
