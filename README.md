# Autonomous Vision Group website

A lightweight, static website for the Autonomous Vision Group (AVG), Koç University. It has no WordPress, servers, databases, external fonts or JavaScript dependencies. Its HTML, CSS, JavaScript and public project images are included locally.

## Preview locally

Open `index.html` in a browser, or run the following from this folder:

```bash
python3 -m http.server 8000
```

Visit http://localhost:8000/.

## Publish on GitHub Pages

1. Decide which GitHub account or organization should own the site. A dedicated organization is useful for sharing maintenance.
2. For a root Pages site, create a public repository named exactly `<owner>.github.io` (replace `<owner>` with the chosen username or organization). If that account already has its root Pages site, use a project repository instead; this website also supports the project subpath.
3. Extract the ZIP **and upload the contents of this directory into the repository root** (not an enclosing directory). The repository root should contain `index.html`, `assets/`, and the other HTML files. Include the empty `.nojekyll` file.
4. On the repository, go to **Settings → Pages → Build and deployment → Source: Deploy from a branch**, choose **main** and **/ (root)**, and Save.
5. GitHub Pages will show the published URL in Settings → Pages when deployment completes.

Official guide: https://docs.github.com/en/pages/quickstart

The former WordPress URL is `https://mysite.ku.edu.tr/fguney/`. Ask Koç IT to configure an HTTP 301 redirect to the published URL, including old subpaths if appropriate. A GitHub Pages custom domain cannot be configured for just a path on a shared university domain.

## Maintain the site

- All structured content lives in **content.json**. Add publications, project entries, announcements, or names there.
- Run **`python3 build.py`** in the repo to regenerate all six HTML pages. Commit the changed JSON and generated HTML. Alternatively, if editing the HTML directly, remember the next build will overwrite manual HTML changes.
- Update the shared appearance in `assets/style.css`.
- Add profile photos to `assets/people/` then set the person's optional `"photo"` field to the relative path, e.g. `"assets/people/alex.jpg"`. If absent, a neutral initials avatar appears. Only use an approved image of the actual person.
- Add a project thumbnail and optional animation to `assets/projects/`; a local thumbnail is displayed instead of auto-playing animations.
- Publication search and year/topic filters run entirely in the visitor's browser. All publication records remain visible without JavaScript.
- The JSON and Python builder are included for maintenance; Pages serves the already-generated HTML.

## Review before public deployment

This is a first draft prepared on 22 December 2026. It is not yet published.

- The nine current group members are taken from Fatma's supplied list. Confirm capitalization and Turkish diacritics, roles, research interests, website/profile links and profile photos. General "Group member" is used for people whose role was not verified. Alumni's original public list was recovered from the WordPress site; Görkay, Merve and Shadi were omitted from current members per the new list but are not assigned an alumni status without confirmation.
- The publication list is explicitly selected, not exhaustive. Scholar presented a block; the entries were gathered from DBLP, arXiv, the old site, and paper/code pages. Confirm venue status (especially 2026 papers) and add missing work before publishing.
- The join page invites inquiries rather than announcing an unverified funded position. Review requirements before publishing.
- Project thumbnails are from the group's published repositories / project pages. Check that reuse of the research figures and any third-party dataset footage is suitable for the public lab website.
- The existing KUIS-AI GitHub organization is linked in the footer as a research-code resource. Change the URL after choosing the new lab repository.

## Sources

- Previous lab/personal website: https://mysite.ku.edu.tr/fguney/ and https://mysite.ku.edu.tr/fguney/group/
- Investigator publication sources: https://scholar.google.com/citations?user=g3UitywAAAAJ&hl=en and https://dblp.org/pid/27/11433.html
- ENSURE: https://ufukavrupa.org.tr/en/success-stories/fatma-guney-i-erc-2023-starting-grant-i-ensure-i-enabling-self-driving-uncertain
- Sadra Safadoust: https://sadrasafa.github.io/ ; Eray Çakar: https://github.com/eraycakar ; Eren Gökmenler: https://tr.linkedin.com/in/eren-gokmenler-060a092b5 ; Oğuzhan Genç: https://tr.linkedin.com/in/oguzhangnc ; Melih Okşak: https://tr.linkedin.com/in/melihok%C5%9Fak
- Individual paper and project links are in content.json and on the public pages.

### Research image source URLs

- Track-On: https://github.com/gorkaydemir/track_on/raw/main/media/demo_output.gif
- PRE-ACT: https://github.com/giddyyupp/PRE-ACT/raw/master/docs/preact.gif
- CarFormer: https://kuis-ai.github.io/CarFormer/resources/carformer-overview.png
- WarpRF: https://kuis-ai.github.io/WarpRF/static/images/teaser.png and https://kuis-ai.github.io/WarpRF/static/images/qual_resized/Truck_color_our.jpg
- ETA: https://github.com/OpenDriveLab/ETA/raw/main/assets/overview.png
- O1O: https://kuis-ai.github.io/O1O/static/images/teaser.png
- StretchBEV: https://kuis-ai.github.io/stretchbev/data/figures/comp/2sec_gifs/test_4042_2sec.gif

Static WebP thumbnails of animated demos are extracted frames from the corresponding original GIFs. No synthetic research results are used.

## December 22 content update

- The header and favicon use AVG's actual Instagram profile image, and the homepage and People page feature recent photos from AVG's own Instagram posts.
- Current member research interests and confirmed PhD roles, and alumni positions, reflect Fatma's supplied updates. Taher Anjary's current position remains unspecified.
- All 26 selected publication records have a local thumbnail. `thumbnail_source` in each record identifies the original project figure, demo, or paper PDF; several previews are figures directly rasterized from their papers. The figures are used as published, without generating synthetic results.
- Official project websites are linked when found. Where a dedicated page could not be verified, use the official project/code repository, author publication page, or paper link. The preview displays static thumbnails to keep the publication list fast, and project cards retain optional click-to-play research demos.
- `events` contains local group photos and direct links to the original Instagram posts. Confirm the photos are approved for reuse on the public website.
- To change alumni positions, edit each object in the `alumni` array; to update the logo edit `assets/brand/avg-logo.jpg`.
