---
layout: archive
title: "CV"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
education:
  - institution: Southeast University
    school: School of Cyber Science and Engineering
    area: Electronic Information
    studyType: Doctoral Studies
    startDate: Mar 2026
    endDate: Present
    advisor:
      name: Guanxiong Shen
      url: https://gxhen.github.io/
  - institution: Southeast University
    school: School of Cyber Science and Engineering
    area: Network and Information Security
    studyType: Master's Studies
    note: Transferred to the doctoral program
    startDate: Sep 2024
    endDate: Mar 2026
    advisor:
      name: Guanxiong Shen
      url: https://gxhen.github.io/
  - institution: Nanjing University of Posts and Telecommunications
    school: College of Internet of Things
    area: Internet of Things Engineering
    studyType: B.Eng.
    startDate: Sep 2020
    endDate: Jun 2024
---

{% include base_path %}

Education
======

{% include cv-education.html entries=page.education %}

Publications
======
  <ul>{% for post in site.publications reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
