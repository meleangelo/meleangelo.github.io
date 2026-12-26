# Source website audit

Audited public website https://meleangelo.github.io and repository master at 38d7c871ed352f0a82ec95959b5f06cc0fdd1d16 (2025-08-24).

The existing R Markdown website has homepage, research, teaching, contact, and seminar links pages with generated HTML in the repository root. It uses Bootstrap 3 and an old portrait. Assets include cv.pdf, images/Angelo_Mele.jpg, and a large files/ archive of documents, code, data and replication ZIPs. The original homepage mentions Wayfair in the present tense; the separate contact page contains a former university office/address. Both should be reviewed. Source _site.yml references styles.css, absent from the tracked tree.

Migration of the research list found two path errors: files/data.RData should be files/data.Rdata, and sexp_all.csv should be files/sexp_all.csv. Fixed in the redesigned publication metadata. Other legacy downloads were checked by exact repository path. Archived binaries were not opened, and all external links were checked structurally but not individually visited.

Design references reviewed for information-architecture ideas (not copied):
- Duncan Watts, https://duncanjwatts.com/research/ — thematic research streams.
- Susan Athey, https://sites.google.com/stanford.edu/susan-athey/home — combined economics and technology biography.
- Sinan Aral, https://www.sinanaral.io/ — research and broader professional work.
- Matthew Jackson, https://economics.stanford.edu/people/matthew-o-jackson — concise economics biography and selected publications.
- Sinan Aral Social Analytics Lab, https://www.sinanaral.io/research/lab — lab-style project narrative.

Sources for enriched metadata:
- https://dash.harvard.edu/entities/publication/73120378-cc06-6bd4-e053-0100007fdf3b (Structural Models of Complementary Choices, 2014, DOI).
- https://cran.r-project.org/web/packages/bigergm/index.html (bigergm package).
