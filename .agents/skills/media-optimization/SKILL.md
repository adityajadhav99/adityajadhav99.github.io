---
name: media-optimization
description: >-
  Use this skill when adding, compressing, resizing, or converting images, animated GIFs,
  or videos on the website to enforce Core Web Vitals, aspect-ratio integrity, and
  accessible motion controls.
---

# Media Optimization Standards

Follow these rules whenever adding new visuals or executing Phase 3 media compression.

## Images

1. **Format & Sizing**:
   - Prefer WebP or optimized JPEG for photographs (`max-width: 1600px`, target `< 250 KB`, hard warning above `500 KB`).
   - Keep UI logos and diagrams crisp (SVG or appropriately scaled PNG matching rendered CSS box size).
2. **HTML Attributes**:
   - Always declare accurate integer `width` and `height` matching the image's natural aspect ratio to prevent Cumulative Layout Shift (CLS).
   - Use `fetchpriority="high"` **only** on the single above-the-fold LCP image (for example, the profile portrait in `contact-details/contact-card.html`); omit `loading="lazy"` on it.
   - Use `loading="lazy"` and `decoding="async"` on below-the-fold images, and **never** combine `fetchpriority="low"` with `loading="lazy"`.
3. **Filenames**:
   - Use lowercase letters, digits, hyphens, or underscores—never spaces in filenames.

## Animated Simulations & Videos (Replacing Heavy GIFs)

1. **Format**: Convert multi-megabyte `.gif` animations into `.mp4` (H.264) and/or `.webm` (VP9) alongside a lightweight static `.webp`/`.jpg` poster frame. Target `< 2 MB` per video (`audit_site.py` warns above `2 MB` for `.mp4`/`.webm` and above `500 KB` for images).
2. **HTML `<video>` Template**:
   ```html
   <video controls loading="lazy" autoplay loop muted playsinline preload="metadata" width="600" height="400" poster="../images/poster.webp">
     <source src="../videos/clip.webm" type="video/webm">
     <source src="../videos/clip.mp4" type="video/mp4">
   </video>
   ```
   - Always include explicit integer `width` and `height` attributes so unloaded lazy videos intersect the viewport properly.
   - Respect `@media (prefers-reduced-motion: reduce)` in JS by pausing `video[autoplay]` elements when reduced motion is enabled.
   - Include an `IntersectionObserver` fallback for browsers lacking native `<video loading="lazy">`.
