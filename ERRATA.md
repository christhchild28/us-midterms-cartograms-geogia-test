# Corrections

Generated from `errata/errata.json`. Do not edit by hand.

- 2026-11-12: Page banners for roster gaps were removed. Every page still shows the "On the ballot" card with the full count, and each gap is still listed here. Banners return for any entry that sets banner or is S1 and open.

## E-2026-015 Idaho and South Dakota Senate: two independents were shown as Democrats

2026-12-26 · Corrected (S2, corrections) · pages: id-2026-senate, sd-2026-senate

**Wrong.** Todd Achilles (Idaho) and Brian Bengs (South Dakota) ran as independents. Their pages and share GIFs labelled them (D) and used Democratic blue.

**Done.** Both are now labelled (I) and shown in purple, as on the Montana and Nebraska Senate pages. The vote counts were not affected by this error.

**Catch.** Each page's party labels are compared with its state candidate list during a refresh.

## E-2026-014 Texas Senate: Ted Brown was given the wrong party

2026-12-26 · Corrected (S2, corrections) · pages: tx-2026-senate

**Wrong.** The source note called Ted Brown an independent. He was the Libertarian Party candidate.

**Done.** The note now gives his party as Libertarian. The map data was not affected by this error.

**Catch.** Party labels in source notes are checked against the state's official results when a page is refreshed.

## E-2026-013 Arizona governor: Risa Lombardo was given the wrong party

2026-12-24 · Corrected (S2, corrections) · pages: az-2026-governor

**Wrong.** The source note called Risa Lombardo an independent. She was the Green Party candidate. The note also did not name Teri Hourihan of the No Labels Party.

**Done.** The note now names both candidates with their parties. The map data was not affected by this error.

**Catch.** Party labels in source notes are checked against the state election office's candidate list when a page is refreshed.

## E-2026-012 Illinois: the maps used 2019 populations, but the note said 2025

2026-12-24 · Corrected (S2, corrections) · pages: il-2026-governor, il-2026-senate

**Wrong.** Both Illinois pages said residents came from the Census Bureau's July 1, 2025 estimates. The county sizes, hexagons and resident shares were built from older 2019 figures (12,671,821 people instead of 12,719,141). The share GIFs said Census 2019.

**Done.** Both maps were redrawn from the 2025 estimates, and the share GIFs now say Census 2025.

**Catch.** The refresh now compares the populations stored in each map with the page's population file and stops if they differ. On this check, all other pages matched.

## E-2026-011 The introduction gave a reason that the numbers do not prove

2026-12-24 · Corrected (S3, corrections) · pages: az-2026-governor, co-2026-governor, co-2026-senate, ga-2026-governor, ga-2026-senate, ia-2026-governor, ia-2026-senate, il-2026-governor, il-2026-senate, ks-2026-governor, mi-2026-governor, mi-2026-senate, mn-2026-governor, mn-2026-senate, ms-2026-senate, nc-2026-senate, nm-2026-governor, nm-2026-senate, nv-2026-governor, ny-2026-governor, oh-2026-governor, or-2026-governor, or-2026-senate, pa-2026-governor, tx-2026-senate, wi-2026-governor

**Wrong.** On pages where the losing candidate carried more land, the introduction said the winner won "because" a given share of residents live in the counties the winner carried. That share describes where people live. It does not prove why someone won. In Mississippi the share was 46%, less than half, so the sentence contradicted itself. The New Mexico Senate page also presented Larry Marker as the winner by land, although he carried fewer counties than Ben Ray Luján and the land split about evenly.

**Done.** The introductions now state the share as a separate fact, and say "count by votes" instead of "count by people". New Mexico Senate now leads with the counties Luján carried. No vote counts changed because of this correction.

**Catch.** The page now contrasts land with votes only when the losing candidate carried both more land and more counties. The wording no longer claims a cause.

## E-2026-010 Kansas governor and Mississippi Senate: the maps showed older votes than their source note said

2026-12-24 · Corrected (S1, corrections) · pages: ks-2026-governor, ms-2026-senate

**Wrong.** Both pages said their counts were from Nov 14, 2026, but the maps, county cards and headline shares used an earlier count. Kansas showed Holscher 551,250 and Masterson 543,612 (50.3% to 49.7%). Mississippi showed Colom 467,930 and Hyde-Smith 465,356 (50.1% to 49.9%). The winners shown were correct. The "On the ballot" card was also missing from both pages, and Mississippi called its two-candidate share a share of "the vote".

**Done.** Both pages now use final state results: Holscher 562,367 and Masterson 551,225 (50.5% to 49.5%); Colom 480,153 and Hyde-Smith 472,122 (50.4% to 49.6% of the votes for those two). The ballot cards are back, and Mississippi's share is labeled correctly.

**Catch.** The map keeps its own copy of the votes, and the Nov 14 update did not change it. The corrections check now compares that copy with the results file, county by county, on every page and fails if they differ.

## E-2026-009 Michigan governor: the ballot count was too high

2026-11-12 · Corrected (S2, corrections) · pages: mi-2026-governor

**Wrong.** Our note said 6 candidates were on the Michigan governor ballot. That count came from Ballotpedia. The Michigan Department of State's official candidate listing shows 5: Benson (Democratic), James (Republican), Hudson (Libertarian), Brandenburg (U.S. Taxpayers) and Campbell (Green). Both major candidates are on our map, so the map is complete.

**Done.** The note now shows 5 and cites the Michigan Department of State. Map data is unchanged.

**Catch.** Write-ins are never counted as ballot candidates. The state election office list outranks other sources, and any disagreement is logged.

## E-2026-008 Texas and North Carolina Senate: ballot counts were too high

2026-11-12 · Corrected (S2, corrections) · pages: tx-2026-senate, nc-2026-senate

**Wrong.** Our notes said 7 candidates were on the Texas Senate ballot and 5 in North Carolina. Both counts came from Ballotpedia. The Texas Secretary of State lists 3 on the ballot (Paxton, Talarico and Brown); the other 4 names were certified write-ins. The North Carolina State Board of Elections lists 4 (Cooper, Whatley, Bray and Dublin); two names in our count were not on its list.

**Done.** Both notes now show the corrected count and cite the state office. Map data is unchanged.

**Catch.** Write-ins are never counted as ballot candidates. The state election office list outranks other sources, and any disagreement is logged.

## E-2026-007 Wisconsin governor: the ballot count was too high

2026-11-12 · Corrected (S2, corrections) · pages: wi-2026-governor

**Wrong.** Our note said 3 candidates were on the Wisconsin governor ballot. That count came from Ballotpedia and included a registered write-in. The Wisconsin Elections Commission's Candidates on Ballot list shows 2: Tiffany (Republican) and Crowley (Democratic). Both are on our map, so the map is complete.

**Done.** The note now shows 2 and cites the Wisconsin Elections Commission. Map data is unchanged.

**Catch.** Write-ins are never counted as ballot candidates. The state election office list outranks other sources, and any disagreement is logged.

## E-2026-006 Nebraska Senate: ballot count corrected again, from three to five

2026-11-12 · Corrected (S3, corrections) · pages: ne-2026-senate

**Wrong.** E-2026-004 said three candidates were on the ballot. Five were: Ricketts, Osborn, Robin Richards, Mike Marvin and Chuck Conboy. Marvin suspended his campaign but stayed on the ballot. The Nebraska Examiner and The Green Papers both report five.

**Done.** The note and card now say five and name the three candidates not shown. Map data is unchanged.

**Catch.** A candidate who suspends a campaign is counted if the state left the name on the ballot. We confirm this against a second source before lowering a count.

## E-2026-005 Georgia and South Carolina Senate: ballot counts were too high

2026-11-12 · Corrected (S2, corrections) · pages: ga-2026-senate, sc-2026-senate

**Wrong.** Our notes said 7 candidates were on the ballot in Georgia and 10 in South Carolina. Both counts came from Ballotpedia and included people who were not on the general election ballot. The Green Papers lists 2 for Georgia (Ossoff and Collins, plus 3 write-ins) and 4 for South Carolina (Andrews, Graham, Whitener and Hackett). The South Carolina vote shares add up to 100% across those four plus write-ins, so no other name was on the ballot. Georgia is now complete on our map.

**Done.** Both notes now show the corrected count and the source. Map data is unchanged.

**Catch.** When two sources disagree, the higher-ranked source wins and the other is logged. A state election office list will replace these when we can read one.

## E-2026-004 Nebraska Senate: ballot count corrected from five to three

2026-11-12 · Corrected (S3, corrections) · pages: ne-2026-senate

**Wrong.** Our note and card said two of five candidates were on the ballot. A July Ballotpedia report listed three on the ballot after the Democratic nominee withdrew. A later Ballotpedia headline counts five names.

**Done.** The page now says three candidates and names Mike Marvin as not shown. It says the count is being confirmed. Map data is unchanged. Superseded by E-2026-006: five candidates were on the ballot.

**Catch.** A roster with conflicting sources shows the lower confirmed count and a caveat until a certified list settles it.

## E-2026-003 The "Votes cast" bar counted only the two shown candidates

2026-11-12 · Corrected (S2, corrections) · pages: al-2026-governor, al-2026-senate, ar-2026-governor, ar-2026-senate, az-2026-governor, co-2026-governor, co-2026-senate, fl-2026-governor, fl-2026-senate, ga-2026-governor, ga-2026-senate, ia-2026-governor, ia-2026-senate, id-2026-governor, id-2026-senate, il-2026-governor, il-2026-senate, ks-2026-governor, ky-2026-senate, la-2026-senate, mi-2026-governor, mi-2026-senate, mn-2026-governor, mn-2026-senate, ms-2026-senate, mt-2026-senate, nc-2026-senate, nd-2026-house, ne-2026-governor, ne-2026-senate, nj-2026-senate, nm-2026-governor, nm-2026-senate, nv-2026-governor, ny-2026-governor, nyc-ad-2026-governor, nyc-council-2026-governor, oh-2026-governor, ok-2026-governor, ok-2026-senate, or-2026-governor, or-2026-senate, pa-2026-governor, sc-2026-governor, sc-2026-senate, sd-2026-governor, sd-2026-senate, tn-2026-governor, tn-2026-senate, tx-2026-senate, wi-2026-governor, wy-2026-governor, wy-2026-senate

**Wrong.** The bar labelled "Votes cast" used the sum of the two shown candidates' votes as its total, so it read as a share of all votes cast. On 53 pages that is not what it measures.

**Done.** Relabelled the bar "Votes for the two shown" on 53 pages. California, a top-two race, keeps "Votes cast". Every page now also has an "On the ballot" card with the candidate count. Numbers are unchanged.

**Catch.** A label that says "votes cast" or "of the vote" must match its denominator. A check for this wording is planned.

## E-2026-002 Thirty-seven more pages map only some of the candidates on the ballot

2026-11-12 · Open (S2, design changes) · pages: ar-2026-governor, ar-2026-senate, az-2026-governor, co-2026-governor, co-2026-senate, fl-2026-governor, fl-2026-senate, ia-2026-senate, id-2026-governor, id-2026-senate, il-2026-governor, il-2026-senate, ky-2026-senate, mi-2026-governor, mi-2026-senate, mn-2026-governor, mn-2026-senate, ms-2026-senate, nc-2026-senate, nd-2026-house, ne-2026-governor, ne-2026-senate, nj-2026-senate, nv-2026-governor, oh-2026-governor, ok-2026-governor, ok-2026-senate, or-2026-governor, or-2026-senate, pa-2026-governor, sc-2026-governor, sc-2026-senate, tn-2026-governor, tn-2026-senate, tx-2026-senate, wi-2026-governor, wy-2026-governor

**Wrong.** According to The Green Papers or Ballotpedia, these pages show two candidates while more were on the ballot. Senate: AR, CO, FL, IA, ID, IL, KY, MI, MN, MS, NC, NE, NJ, OK, OR, SC, TN, TX. Governor: WY, AR, AZ, CO, FL, ID, IL, MI, MN, NE, NV, OH, OK, OR, PA, SC, TN, WI. House: ND. Shares on these pages are shares of the two shown candidates, not of all votes. California (top-two), Alabama, Georgia, Kansas, New Mexico, New York (including the two New York City pages), Louisiana, Iowa governor, Wyoming Senate and the South Dakota races are complete. All 54 pages have now been checked.

**Done.** Added a dated note with the count, names where known, and a source link to each audited page. Map data is unchanged. The audit continues; each result is added here.

**Catch.** Same as E-2026-001.

## E-2026-001 Montana Senate map shows two of the candidates on the ballot

2026-11-11 · Disclosed on page (S2, design changes) · pages: mt-2026-senate

**Wrong.** The page maps Seth Bodnar (independent) and Kurt Alme (Republican) only. It leaves out Democrat Alani Bankhead, Libertarian Kyle Austin and one write-in candidate. The headline share is therefore a share of the two shown candidates' votes, not of all votes.

**Done.** Added a dated note at the top of the page that names the omitted candidates and says what the shares mean. The map data is unchanged. A full four-candidate version is planned.

**Catch.** Every race must list its full ballot, and any omitted candidate must appear in a page note. A check for this is being built.

