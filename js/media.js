/**
 * media.js - Accessible motion controls and progressive lazy-load fallback for HTML5 <video>.
 */
document.addEventListener('DOMContentLoaded', () => {
    const reducedMotionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');

    function syncReducedMotion(prefersReducedMotion) {
        for (const video of document.querySelectorAll('video[autoplay]')) {
            if (prefersReducedMotion) {
                video.removeAttribute('autoplay');
                video.pause();
            }
        }
    }

    syncReducedMotion(reducedMotionQuery.matches);
    reducedMotionQuery.addEventListener('change', (event) => {
        syncReducedMotion(event.matches);
    });

    // Progressive IntersectionObserver fallback for browsers without native <video loading="lazy">
    const supportsLazyMedia = Object.hasOwn(HTMLMediaElement.prototype, 'loading');
    if (!supportsLazyMedia && 'IntersectionObserver' in window) {
        const lazyVideos = document.querySelectorAll('video[loading="lazy"]');
        if (!lazyVideos.length) return;

        const mediaObserver = new IntersectionObserver(
            (entries, observer) => {
                for (const entry of entries) {
                    if (!entry.isIntersecting) continue;
                    const video = entry.target;

                    if (video.dataset.poster) {
                        video.poster = video.dataset.poster;
                        delete video.dataset.poster;
                    }
                    if (video.dataset.preload) {
                        video.preload = video.dataset.preload;
                        delete video.dataset.preload;
                    }
                    for (const source of video.querySelectorAll('source[data-src]')) {
                        source.src = source.dataset.src;
                        delete source.dataset.src;
                    }

                    video.load();
                    if (video.hasAttribute('autoplay') && !reducedMotionQuery.matches) {
                        video.play().catch(() => {});
                    }
                    observer.unobserve(video);
                }
            },
            { rootMargin: '200px 0px' }
        );

        for (const video of lazyVideos) {
            if (video.hasAttribute('poster')) {
                video.dataset.poster = video.getAttribute('poster');
                video.removeAttribute('poster');
            }
            if (video.hasAttribute('preload') && video.getAttribute('preload') !== 'none') {
                video.dataset.preload = video.getAttribute('preload');
            }
            video.preload = 'none';

            for (const source of video.querySelectorAll('source[src]')) {
                source.dataset.src = source.getAttribute('src');
                source.removeAttribute('src');
            }
            mediaObserver.observe(video);
        }
    }
});
