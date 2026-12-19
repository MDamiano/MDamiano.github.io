---
title: About Me
layout: page
---

{% include horizon.html heading="About Me" %}
<article class="biography">
  <header>
    <div class="bio-identity">
      <picture>
        <source type="image/webp" srcset="{{ '/assets/images/portrait.webp' | relative_url }}">
        <img width="1080" height="1080" fetchpriority="high" src="{{ site.picture | relative_url }}" alt="{{ site.name }}">
      </picture>
      <div class="actions"><a class="primary" href="{{ site.resume-url | relative_url }}" download>Download CV</a></div>
    </div>
    <div class="bio-text">
      <p class="lead">I am an astrophysicist and Research Data Scientist at NASA’s Jet Propulsion Laboratory, California Institute of Technology. My research focuses on understanding the atmospheres of planets beyond our Solar System, with particular interest in temperate and potentially habitable worlds.</p>
      <p>Much of my work revolves around a fundamental question: how much can we learn about a distant planet from the light we receive from it? I develop atmospheric models and Bayesian retrieval frameworks to investigate the composition, thermal structure, and cloud properties of exoplanetary atmospheres through reflection, thermal emission, and transmission spectroscopy.</p>
      <p>I am particularly interested in the search for potential biosignatures and the physical and chemical conditions under which we can interpret them. Part of this research involves investigating the observational capabilities of future space telescopes, including the Habitable Worlds Observatory, and how their design will influence our ability to characterize Earth-like planets.</p>
      <p>Alongside my work in astrophysics, I develop machine learning methods for scientific applications. These include molecular detection algorithms, neural network emulators of radiative transfer models, and techniques to accelerate Bayesian inference.</p>
      <p>My academic journey began in Palermo, Italy, where I studied physics at the University of Palermo. I subsequently moved to London to pursue a Ph.D. in Astronomy at University College London, working on exoplanet spectroscopy and machine learning using observations from space- and ground-based telescopes. In 2018, I joined JPL as a Postdoctoral Fellow, before transitioning to my current position in 2022.</p>
    </div>
  </header>
  <section>
    <h2>Professional Experience</h2>
    <ol class="bio-records bio-timeline" role="list">
      <li>
        <h3>Research Data Scientist</h3>
        <p class="bio-dates">October 2022 to present</p>
        <p>NASA Jet Propulsion Laboratory, California Institute of Technology</p>
      </li>
      <li>
        <h3>JPL Postdoctoral Fellow</h3>
        <p class="bio-dates">November 2018 to October 2022</p>
        <p>NASA Jet Propulsion Laboratory, California Institute of Technology</p>
      </li>
      <li>
        <h3>Research Associate</h3>
        <p class="bio-dates">December 2015 to December 2020</p>
        <p>Palermo Astronomical Observatory, National Institute for Astrophysics (INAF), Italy</p>
      </li>
    </ol>
  </section>
  <section>
    <h2>Education</h2>
    <ul class="bio-records" role="list">
      <li>
        <h3>PhD in Astronomy</h3>
        <p class="bio-dates">December 2015 to January 2019</p>
        <p>Department of Physics and Astronomy, University College London, United Kingdom</p>
        <p><strong>Thesis:</strong> <i>From space to ground: planetary atmospheres revealed through a machine learning approach</i></p>
        <p class="bio-supervisors"><strong>Supervisors:</strong> Prof. Giovanna Tinetti, Dr. Giuseppina Micela, and Dr. Ingo P. Waldmann.</p>
      </li>
      <li>
        <h3>MSc in Physics</h3>
        <p class="bio-dates">December 2013 to October 2015</p>
        <p>Department of Physics and Chemistry, University of Palermo, Italy</p>
        <p><strong>Thesis:</strong> <i>Exoplanetary atmospheres: simulation of high-resolution spectra for the iLocator and the HIRES instruments</i></p>
        <p class="bio-supervisors"><strong>Supervisors:</strong> Prof. Giovanni Peres and Dr. Giuseppina Micela.</p>
      </li>
      <li>
        <h3>BSc in Physics Science</h3>
        <p class="bio-dates">November 2010 to December 2013</p>
        <p>Department of Physics and Chemistry, University of Palermo, Italy</p>
        <p><strong>Thesis:</strong> <i>Exoplanets and stellar activity in the IR-band</i></p>
        <p class="bio-supervisors"><strong>Supervisors:</strong> Prof. Giovanni Peres and Dr. Giuseppina Micela.</p>
      </li>
    </ul>
  </section>
  <section>
    <h2>Grants and Fellowships</h2>
    <ul class="bio-list" role="list">
      <li>Space Telescope Science Institute (STScI) grants for HST and JWST observations, 2020 to present.</li>
      <li>Jet Propulsion Laboratory (JPL/Caltech) Postdoctoral Fellowship, November 2018.</li>
      <li>ERC-INAF PhD studentship, December 2015.</li>
    </ul>
  </section>
  <section>
    <h2>Awards and Honors</h2>
    <ul class="bio-list" role="list">
      <li><strong>Multiple JPL Voyager Bonus Awards</strong></li>
      <li><strong lang="it">Tessera Preziosa del mosaico di Palermo</strong><br>Recognition for outstanding citizens of Palermo, September 2018.</li>
    </ul>
  </section>
</article>