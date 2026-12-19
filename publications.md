---
title: Publications
layout: page
---

{% assign publications = site.data.publications %}

{% capture pub_metrics %}
<div class="metrics">
  <span><strong>{{ publications.stats.refereed_publications }}</strong> Refereed publications</span>
  <span><strong>{{ publications.stats.first_author_papers }}</strong> First-author papers</span>
  <span><strong>{{ publications.stats.h_index }}</strong> h-index (Google Scholar)</span>
</div>
{% endcapture %}
{% include horizon.html extra=pub_metrics %}
<div class="bibliography">
<div class="catalog">
  <nav class="jump" aria-label="Publication sections">
    <a href="#first-author-peer-reviewed">First author</a>
    <a href="#co-author">Co-author</a>
    <a href="#conference-proceedings-and-white-papers">Proceedings and white papers</a>
  </nav>
  <div class="actions"><a href="{{ '/damiano.bib' | relative_url }}" download="damiano.bib" class="primary"><img src="{{ '/assets/images/bib_logo.png' | relative_url }}" alt="" title="BibTex" /><span class="external-databases__label">Download BibTeX</span></a></div>
</div>
<div class="external-databases">
<strong>External Databases</strong>
<div class="external-databases__list">
<a href="https://arxiv.org/search/?searchtype=author&query=Damiano%2C+M" target="_blank" rel="noopener noreferrer" class="external-databases__item"><img src="{{ '/assets/images/arxiv_logo.jpg' | relative_url }}" alt="arXiv logo" title="arXiv" /><span class="external-databases__label">arXiv</span></a>
<a href="https://orcid.org/0000-0002-1830-8260" target="_blank" rel="noopener noreferrer" class="external-databases__item"><img src="{{ '/assets/images/orcid_clear.png' | relative_url }}" alt="ORCID logo" title="ORCID" /><span class="external-databases__label">ORCID</span></a>
<a href="https://www.researchgate.net/profile/Mario_Damiano2" target="_blank" rel="noopener noreferrer" class="external-databases__item"><img src="{{ '/assets/images/researchgate_logo.png' | relative_url }}" alt="ResearchGate logo" title="ResearchGate" /><span class="external-databases__label">ResearchGate</span></a>
<a href="https://scholar.google.com/citations?user=UQIVvi0AAAAJ&hl=en" target="_blank" rel="noopener noreferrer" class="external-databases__item"><img src="{{ '/assets/images/google_scholar_logo.png' | relative_url }}" alt="Google Scholar logo" title="Google Scholar" /><span class="external-databases__label">Google Scholar</span></a>
<a href="https://ui.adsabs.harvard.edu/search/filter_database_fq_database=AND&filter_database_fq_database=database%3A%22astronomy%22&fq=%7B!type%3Daqp%20v%3D%24fq_database%7D&fq_database=(database%3A%22astronomy%22)&p_=0&q=author%3A%22Damiano%2C%20Mario%22&sort=date%20desc%2C%20bibcode%20desc" target="_blank" rel="noopener noreferrer" class="external-databases__item"><img src="{{ '/assets/images/ads_clear.png' | relative_url }}" alt="NASA ADS logo" title="NASA ADS" /><span class="external-databases__label">NASA ADS</span></a>

</div>
</div>

{% for section in publications.sections %}
<section class="bibliography__section" aria-labelledby="{{ section.id }}">
  <h2 id="{{ section.id }}">{{ section.title }}</h2>
  <ol reversed>
    {% for entry in section.entries %}
    <li id="{{ entry.cite_key }}">
      <div class="bibliography__row">
        <div>
          <h3>{{ entry.title_html | default: entry.title }}</h3>
          <p class="bibliography__authors">{{ entry.authors_html }}</p>
        </div>
        <div class="bibliography__references">
          <span>{{ entry.display_date }}</span>
          <a href="{{ entry.link_url }}">{{ entry.link_label }}</a>
          {% for link in entry.additional_links %}
          <a href="{{ link.url }}">{{ link.label }}</a>
          {% endfor %}
        </div>
      </div>
    </li>
    {% endfor %}
  </ol>
</section>
{% endfor %}
</div>