# D&RoL members by sub-theme

Radial chart of the Hub's active Democracy & Rule of Law members by sub-theme, for humanityhub.org. Each organisation links to its profile in the member directory (humanityhub.org/community/) and shows the logo used there.

Data snapshot: 16 December 2026, from the Airtable base "Democracy & Rule of Law", table "Thematically Relevant Organisation" (Membership Status = Active, fields "Sub-theme (reviewed)" and "Extra sub-theme"). 81 organisations, 107 sub-theme assignments, 26 organisations in two sub-themes. "Other" is left out, as in the Airtable chart.

## Files

- `dist/dorl-subthemes.html`: the fragment the website loads. Do not edit by hand; rebuild it.
- `src/members.json`: one row per organisation: name in Airtable, sub-theme number, extra sub-theme number, directory slug (null when the organisation has no directory page yet).
- `src/directory.json`: directory slug to display name and logo path (under /wp-content/uploads/).
- `src/fragment.html`: the template (styles, markup, script). Data goes in at `/*__DATA__*/null`.
- `src/build.py`: builds `dist/` from the three files above (`python3 src/build.py`).
- `shortcoder-snippet.html`: the code for the Shortcoder snippet.

## Publishing

1. Upload the folder to a public repo `thehaguehumanityhub/dorl-chart` (upload files, do not use the web pencil editor, which corrupts special characters).
2. Copy the commit hash and put it in place of `COMMIT_SHA` in the snippet.
3. In WordPress, Shortcoder: new snippet named `dorl-subthemes`, paste the snippet, save.
4. Place `[sc name="dorl-subthemes"]` on the page. Test on Stuurlui's test environment first if possible.
5. For each update: rebuild, upload, then update the commit hash in the snippet.

## Updating

- A member gets a directory page: add its slug to `members.json` and an entry to `directory.json` (name and logo path, as shown on the community page), rebuild.
- A member changes sub-theme or joins/leaves: edit `members.json`, rebuild.
- Logos load from the Hub's own media library, so a logo replaced in WordPress under the same file name updates automatically; a new file name needs `directory.json` updated.
- Broken or missing logos fall back to an initials tile.

## Organisations without a directory page (16 December 2026)

Cities Northern Netherlands, Stichting Netra News, Justice for All (J4ALL) Consulting, The Reckoning Project, Legitmov, Simon Milligan, Art of Living, Centre for Effective Altruism, Sudan Futures Platform, Stonemason Consulting, Hague Institute for Innovation of Law (HiiL), Cadre Global, Good Growth Ventures, Global Voices, Syria Justice and Accountability Centre (SJAC), Transparency International Georgia. They show with initials and "Profile coming soon".

Matching to check: "Bodhi Global Analysis" (Airtable) is matched to "Bodhi Europe B.V." in the directory.
