(() => {
      const host = document.getElementById('blog-feed');
        if (!host) return;
          fetch('./data/blog-posts.json', { cache: 'no-store' })
              .then(r => r.ok ? r.json() : [])
                  .then(posts => {
                          if (!Array.isArray(posts) || !posts.length) {
                                    host.textContent = '새 블로그 글을 준비하고 있습니다.';
                                            return;
                          }
                                posts.slice().reverse().forEach(post => {
                                            const card = document.createElement('article');
                                                    card.className = 'case';
                                                            const body = document.createElement('div');
                                                                    body.className = 'case-body';
                                                                            const meta = document.createElement('div');
                                                                                    meta.className = 'case-place';
                                                                                            meta.textContent = post.published || '삼정싱크 블로그';
                                                                                                    const title = document.createElement('h3');
                                                                                                            title.textContent = post.title || '삼정싱크 새 시공 글';
                                                                                                                    const content = document.createElement('div');
                                                                                                                            content.className = 'blog-copy';
                                                                                                                                    content.innerHTML = post.content || '';
                                                                                                                                            const link = document.createElement('a');
                                                                                                                                                    link.className = 'case-link';
                                                                                                                                                            link.href = post.url;
                                                                                                                                                                    link.target = '_blank';
                                                                                                                                                                            link.rel = 'noopener noreferrer';
                                                                                                                                                                                    link.textContent = '네이버 블로그 원문 보기';
                                                                                                                                                                                            body.append(meta, title, content, link);
                                                                                                                                                                                                    card.append(body);
                                                                                                                                                                                                            host.append(card);
                                });
                  })
                      .catch(() => { host.textContent = '블로그 글을 불러오지 못했습니다.'; });
})();

                          }
                  })
})