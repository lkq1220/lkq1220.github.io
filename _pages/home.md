---
layout: default
title: "Home"
permalink: /
sidebar: true
---

## About Me

<span class='anchor' id='about-me'></span>
I am currently a postdoctoral research fellow with the Communication Theory Lab at King Abdullah University of Science and Technology (KAUST), under the supervision of [Prof. Mohamed-Slim Alouini](https://www.kaust.edu.sa/en/study/faculty/mohamed-slim-alouini). 

Prior to this, I received my Ph.D. degree with the College of Surveying and Geo-Informatics Tongji University (Top 8 in China mainland, QS rankings 2026), Shanghai, China, in 2024, under the supervision of [Prof. Tong Hao](https://celiang.tongji.edu.cn/info/1300/2387.htm). From 2021 to 2023, I was a visiting Ph.D. student at the Center for Wireless Communications, University of Oulu, Oulu, Finland, under the supervision of [Prof. Hirley Alves](https://sites.google.com/view/hirley-alves). 

My main research focuses on sustainable and massive underground infrastructure monitoring.

<div class="research-tags">
  <span class="research-tag">Internet of Underground Things</span>
  <span class="research-tag">Wireless Underground Sensor Networks</span>
  <span class="research-tag">Wireless Energy Transfer</span>
  <span class="research-tag">LoRaWAN</span>
  <span class="research-tag">Space-Air-Ground-Underground Integrated Networks</span>
  <span class="research-tag">Deep Reinforcement Learning</span>
  <span class="research-tag">Optimization</span>
</div>

## 🔥 News

<div class="news-section">
  <ul class="news-timeline">
    <li>
      <span class="news-date">Mar. 2025</span>
      <span class="news-text">Started as a Postdoctoral Research Fellow at King Abdullah University of Science and Technology (KAUST).</span>
    </li>
  </ul>
  <details class="news-archive">
    <summary class="news-toggle-btn">View Earlier News</summary>
    <ul class="news-timeline news-timeline-archive">
      <li>
        <span class="news-date">Dec. 2024</span>
        <span class="news-text">Launched personal blog.</span>
      </li>
    </ul>
  </details>
</div>


<div class="site-stats">
  <script defer src="https://events.vercount.one/js"></script>
  <span hidden aria-hidden="true">
    <span id="vercount_value_page_pv"></span>
    <span id="vercount_value_site_uv"></span>
  </span>
  <span class="site-stat-item">
    Views <span
      id="site_stat_views"
      data-floor="{{ site.data.site_stats.views }}"
      aria-live="polite"
    >{{ site.data.site_stats.views }}</span>
  </span>
  <span class="site-stat-item">
    Visitors <span
      id="site_stat_visitors"
      data-floor="{{ site.data.site_stats.visitors }}"
      aria-live="polite"
    >{{ site.data.site_stats.visitors }}</span>
  </span>
  <span class="site-stat-item">
    Citations <span id="total_cit" title="Google Scholar · Last updated {{ site.data.google_scholar_stats.updated }} UTC">{{ site.data.google_scholar_stats.citedby }}</span>
  </span>
  <script>
    (function () {
      try {
        var stored = JSON.parse(localStorage.getItem('lkq_site_stats_v1') || '{}');
        [
          ['site_stat_views', 'views'],
          ['site_stat_visitors', 'visitors']
        ].forEach(function (counter) {
          var node = document.getElementById(counter[0]);
          var floor = Number(node.textContent);
          var saved = Number(stored[counter[1]]);
          if (Number.isSafeInteger(saved) && saved > floor) {
            node.textContent = String(saved);
          }
        });
      } catch (error) {
        // The published floor remains visible when storage is unavailable.
      }
    })();
  </script>
</div>
