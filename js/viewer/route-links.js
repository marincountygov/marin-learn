// Marin Learn - In-app links: the course link on the Notes, Slides and Quiz pages, and the wiring of every link with a data-route
// (the course link, theme badges) or on a card's name. The app name in the header goes to the catalog.

function escapeHtml(str) {
  return String(str ?? '').replace(/[&<>"']/g, tag => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  }[tag] || tag));
}

// The course a Notes, Slides or Quiz page belongs to, as a link back to the course page.
export function courseLinkHtml(name, setSlug) {
  const route = { set: setSlug };
  return `<p class="viewer-course">Course: <a href="?set=${escapeHtml(encodeURIComponent(setSlug))}" data-route="${escapeHtml(JSON.stringify(route))}">${escapeHtml(name)}</a></p>`;
}

// Ordinary clicks use in-app navigation; modified clicks keep the browser's open-in-new-tab behavior because the links are real links.
export function wireRouteLinks(container, onNavigate) {
  container.querySelectorAll('a[data-route], [data-card] .app-card__title a').forEach(link => {
    link.addEventListener('click', event => {
      if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      // A card's link is drawn by the shell, so its route is its address.
      const route = link.dataset.route ? JSON.parse(link.dataset.route) : Object.fromEntries(new URLSearchParams(link.getAttribute('href').split('?')[1]));
      onNavigate({ set: route.set || null, view: route.view || null, resource: route.resource || null, theme: route.theme || null, hash: route.hash || null });
    });
  });
}
