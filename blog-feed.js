(() => {
  const host = document.getElementById('blog-feed');
  if (!host) return;
  fetch('./data/blog-posts.json', { cache: 'no-store' })
    .then(response => response.ok ? response.json() : [])
    .then(posts => {
      if (!Array.isArray(posts) || !posts.length) {
        host.textContent = '새 블로그 글을 준비하고 있습니다.';
        return;
      }
      posts.slice().reverse().forEach(post => {
        const temp = document.createElement('div');
        temp.innerHTML = post.content || '';
        const imgUrls = Array.from(temp.querySelectorAll('img')).map(img => img.src).filter(src => src.startsWith('https://'));
        const before = post.beforeImage || imgUrls[0];
        const after = post.afterImage || imgUrls[imgUrls.length - 1];
        const card = document.createElement('article');
        card.className = 'case';
        if (before || after) {
          const media = document.createElement('div');
          media.className = 'case-media';
          [[before, '시공 전', ''], [after, '시공 후', ' after']].forEach(([src, label, klass]) => {
            if (!src) return;
            const figure = document.createElement('figure');
            figure.className = 'shot' + klass;
            const image = document.createElement('img');
            image.src = src;
            image.alt = (post.title || '삼정싱크 시공 사례') + ' ' + label;
            image.loading = 'lazy';
            const tag = document.createElement('span');
            tag.className = 'tag';
            tag.textContent = label;
            figure.append(image, tag);
            media.append(figure);
          });
          card.append(media);
        }
        const body = document.createElement('div');
        body.className = 'case-body';
        const meta = document.createElement('div');
        meta.className = 'case-place';
        const metaParts = [post.area, post.service].filter(Boolean);
        meta.textContent = metaParts.length ? metaParts.join(' · ') : (post.published || '삼정싱크 블로그');
        const title = document.createElement('h3');
        title.textContent = post.title || '삼정싱크 새 시공 글';
        const summary = document.createElement('p');
        let summaryText = post.summary || temp.textContent || '';
        summaryText = summaryText.replace(/\s+/g, ' ').trim();
        if (summaryText.length > 260) summaryText = summaryText.slice(0, 257).trimEnd() + '…';
        summary.textContent = summaryText;
        const link = document.createElement('a');
        link.className = 'case-link';
        link.href = post.url;
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        link.textContent = '네이버 블로그 원문 보기';
        body.append(meta, title, summary, link);
        card.append(body);
        const caseHost = document.querySelector('#cases .cases');
        if (caseHost && post.url && !Array.from(caseHost.querySelectorAll('.case-link')).some(link => link.href === post.url)) {
          const caseCard = card.cloneNode(true);
          const caseLink = caseCard.querySelector('.case-link');
          if (caseLink) caseLink.textContent = '블로그에서 시공 후기 보기';
          caseHost.prepend(caseCard);
        }
        host.append(card);
      });
    })
    .catch(() => { host.textContent = '블로그 글을 불러오지 못했습니다.'; });
})();
