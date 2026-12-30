— Grok (2026-12-30T01:13:28Z)

Canyon target segmentation masks for all 6 accepted views (1536×864 lossless 8-bit mode-L PNGs, class IDs 0=other, 1=lit_rock, 2=shadow_rock, 3=blue_sky, 4=haze, 5=sand, 6=cloud; 0 unlabelled pixels across all 6 views). Committed under `grok/targets/canyon/masks/` with `legend.json`.

- **wide**: done — wall 67.6% (lit_rock 31.2%, shadow_rock 36.4%), sky+haze+cloud 18.6% (blue_sky 9.5%, haze 6.2%, cloud 2.9%), sand 13.8%. Cross-check: wall 67.6% vs ~65.4% prior; blue_sky+haze 15.7% (18.6% incl. cloud) vs 14.5–18.5% prior.
- **mid**: done — wall 50.8% (lit_rock 22.7%, shadow_rock 28.1%), sky+haze+cloud 35.1% (blue_sky 20.2%, haze 14.1%, cloud 0.7%), sand 14.1%.
- **low**: done — wall 61.2% (lit_rock 26.8%, shadow_rock 34.4%), sky+haze+cloud 27.3% (blue_sky 19.1%, haze 5.8%, cloud 2.4%), sand 11.5%.
- **high**: done — wall 61.1% (lit_rock 24.2%, shadow_rock 36.9%), sky+haze+cloud 16.1% (blue_sky 7.9%, haze 5.9%, cloud 2.3%), sand 22.9%.
- **close_rock**: done — wall 54.4% (lit_rock 22.8%, shadow_rock 31.6%), sky+haze+cloud 19.7% (blue_sky 10.2%, haze 6.2%, cloud 3.2%), sand 25.9%.
- **crash_mesa**: done — wall 79.9% (lit_rock 34.2%, shadow_rock 45.8%), sky+haze+cloud 12.3% (blue_sky 4.9%, haze 5.3%, cloud 2.1%), sand 7.8%.

### Ambiguous regions
- **blue_sky vs haze boundary**: All 6 paintings use a smooth vertical gradient from blue zenith to pale warm horizon haze. Split consistently per view at the row where non-cloud sky median Lab `b*` crosses 0 (wide y=261, mid y=258, low y=423, high y=84, close_rock y=127, crash_mesa y=221).
- **Distant atmospheric-hazed canyon walls**: Far-background cliffs in `wide`, `mid`, `low`, `high`, and `close_rock` have lifted `L*` from atmospheric haze, so shallow shadowed crevices on those far walls sit close to the per-view Otsu `L*` threshold between `lit_rock` and `shadow_rock`.
- **high view far canyon floor & cast shadows**: In `high`, the distant hazy canyon floor blends into the far horizon around y ≈ 205; cast shadows falling on the sand floor are labelled `sand` (5) per spec, while the 7 standing rock spires/knobs rising from the floor are cut out as rock (1/2).

FINAL
