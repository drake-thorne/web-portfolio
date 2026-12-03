// Theme toggle (light / dark). The stored choice is applied before first
// paint by the inline script in each page's <head>; this wires up the button.
function initThemeToggle() {
    const root = document.documentElement;
    const button = document.querySelector('.theme-toggle');
    const media = window.matchMedia('(prefers-color-scheme: dark)');
    if (!button) return;

    const stored = () => {
        try { return localStorage.getItem('theme'); } catch (e) { return null; }
    };

    const current = () => {
        const attr = root.getAttribute('data-theme');
        if (attr === 'light' || attr === 'dark') return attr;
        return media.matches ? 'dark' : 'light';
    };

    function apply(theme, persist) {
        root.setAttribute('data-theme', theme);
        button.setAttribute('aria-label', theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
        const meta = document.querySelector('meta[name="theme-color"]');
        if (meta) meta.setAttribute('content', theme === 'dark' ? '#070708' : '#f7f7f9');
        if (persist) {
            try { localStorage.setItem('theme', theme); } catch (e) { /* private mode */ }
        }
    }

    apply(current(), false);
    button.addEventListener('click', () => apply(current() === 'dark' ? 'light' : 'dark', true));

    if (media.addEventListener) {
        media.addEventListener('change', () => {
            if (!stored()) apply(media.matches ? 'dark' : 'light', false);
        });
    }
}

// Blog category filters
function initBlogFilters() {
    const filters = document.querySelectorAll('.filter');
    const posts = document.querySelectorAll('.posts--full li');
    if (!filters.length || !posts.length) return;

    filters.forEach(btn => {
        btn.addEventListener('click', () => {
            const value = btn.dataset.filter;
            filters.forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
            posts.forEach(post => {
                post.hidden = value !== 'all' && post.dataset.category !== value;
            });
        });
    });
}

document.addEventListener('DOMContentLoaded', () => {
    initThemeToggle();
    initBlogFilters();
});
