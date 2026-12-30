# Anime tear conventions (research for anime_fx.tears v2, 2026-12-30)

Sources read (tutorial text and trope pages only; no images copied):
- Anime Art Academy, "Top tips for drawing expressions" part 4 (crying) and part 6 (intense crying): https://animeartacademy.artstation.com/projects/o2vBxL , https://animeartacademy.artstation.com/projects/149n3G
- AnimeOutline, "4 Ways to Draw Crying Anime Eyes": https://www.animeoutline.com/4-ways-to-draw-crying-anime-eyes/
- Easy Drawing Guides, anime boy crying / crying face: https://easydrawingguides.com/how-to-draw-an-anime-boy-crying/
- Clip Studio Tips, "A Helpful Guide to Eyes" (lower lid / waterline): https://tips.clip-studio.com/en-us/articles/2605
- TV Tropes, Ocular Gushers (the comedic waterfall): https://tvtropes.org/pmwiki/pmwiki.php/Main/OcularGushers
- Neco's own spec (2026-12-30), which is the deciding source.

## What the sources agree on (in my words)
1. Anime crying is drawn as STREAMS, not single realistic drops. Single drops are used only at the very start or for quiet, held-back crying.
2. The water collects first on the lower lid (the waterline between the lashes and the eye white), so the lower lid and the eye get extra shine before anything runs.
3. The main stream leaves the lower lid at the outer half of the eye and follows the cheek's shape down; it does not fall straight down through the air.
4. It ends at the jaw/chin, where it gathers into a bead and drops fall from the chin.
5. Heavy crying = wider streams; a sad face goes with it (brows up in the middle, mouth open).
6. The waterfall that arcs out from the eyes and floods the floor is a COMEDY device (Ocular Gushers), used for exaggerated, minor upsets, not for real sadness.
7. None of the sources gives measured widths; tutorials draw tears flat-filled with a light outline and a white shine strip along one side.

## Numbers we use (our spec, from Neco + the above; tunable in library/tears.library.json)
| item | value | why |
|---|---|---|
| band width leaving the lid | 0.9 x eye width | Neco: "almost the width of the entire eye" |
| width at 30 % of the run | 0.52 x eye width | the stream narrows as it follows the cheek |
| width at the chin | 0.40 x eye width | still a heavy stream at the chin, then beads |
| path | on the skin, gravity + 55 % pull toward a chin target offset 0.22 eye widths to that eye's side, small meander | "runs down to the chin" without crossing to the other side |
| ramp in | 0.5 s from the lid to the chin | Neco brief |
| bead at the chin | radius 0.075 eye width, grows over each 0.36 s drip | standard chin bead |
| chin drops | radius 0.06 eye width, every 0.36 s, soak into clothes on contact | no pass-through |
| cel look | flat #a8dcff fill, shade strip on one edge (last 20 %), white highlight band 14-34 % across, dark-blue ink #1e4a96, held on 2s | DBZS cel |
| cry_well | water lens across 94 % of the lower lid, 0.11 eye width deep, 3 glints + 2 extra iris highlights, overflows into cry_stream at 0.9 s | "eyes glossier first" |
| cry_gag | only on request; 28 mm thick arcs aimed out + up from the lids, 1.7 m/s with a bounce, splash crowns, puddles that grow on the floor | comedy waterfall |
