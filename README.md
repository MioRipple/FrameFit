# FrameFit · One label, two crops

Can the same CSS `object-position` keep a product label clear of two different overlays? A center point can stay visible while the first letter vanishes. FrameFit checks the whole protected rectangle and reports which layouts set the limits. It can also tell when a layout change beats a new photo.

Open **demo.html** locally. At 95%, both rails hide 10 pixels. Split the positions to 83% and 98% to clear both rails. Alternatively, narrow the right rail by 20 px. The only shared horizontal position is then 94%. The demo uses a synthetic calibration chart and actual CSS object fitting. Its three presets illustrate the fixture. The solver accepts other inputs.

## Try your own layout

Python 3.10+ with the standard library, from the repository root:

```sh
python3 framefit.py < split.json
python3 -m unittest -v
```

Copy the input structure in split.json. Positive source dimensions and protected [left, top, right, bottom] edges use the same already oriented raster pixel coordinates. A named view contains [width, height, left inset, top inset, right inset, bottom inset] in CSS pixels. Use integer measurements. For multiple protected items, take their bounding box.

Use `object-fit: cover` with the returned x and y percentages. A shared result covers every named view. Per-view means separate CSS rules, with either a geometric conflict or insufficient shared percentage precision. Limits are exact fractions of overflow, with binding view names. A tie reports the first view. A change-layout result means no position works on the listed axes. Need-precision means some exact solution exists but cannot be expressed on the two-decimal percentage grid.

Scope is one untransformed image at discrete content-box sizes with rectangular safe areas. Supply a margin for device rounding. If an overlay floats inside a frame, a strip covering it may exclude a usable layout. Curved masks, transitions, untested sizes and substitutions via picture or srcset need separate review.

## Verify the Knolo evidence

The five cards cover intake, geometry, intersection, precision and a worked counterexample. For an agent, start with the card matching the decision at hand, gather the actual inputs and run the solver. Quote a receipt for the rule used. Record the calculation separately. The receipt authenticates the retrieval, not the correctness of a CSS decision or the state of a live page.

Tested on Linux, Node 24 and Python 3.12. Only the initial package install requires a registry. No account, model or remote service is used for testing.

```sh
npm ci --ignore-scripts --no-audit --no-fund
python3 check.py
python3 replay.py
```

- **check.py** checks all five committed redacted receipts using the pinned CLI. It checks the query for each filename, compares both output objects, checks the pack and binds the citation to the actual bundle bytes.
- **replay.py** mounts a disposable copy over local stdio with @knolo/mcp 0.2.4. It checks status and verification, performs five searches, reads back each entire hit and compares it with its Markdown source. It exports, verifies and cites each fresh query, then exercises an unrelated query with zero hits. Run `python3 replay.py new-proofs` to keep fresh outputs in a new directory. Fresh receipt IDs and timestamps can differ.
- **test_framefit.py** tests geometry independently, including direct projection at 10,001 positions on each of 240 deterministic axes.

For a single receipt:

```sh
node_modules/.bin/knolo receipt verify proofs/05-fixture.json --pack files.v5
node_modules/.bin/knolo receipt cite proofs/05-fixture.json --pack files.v5
```

To rebuild from the five original notes in a clean checkout, run the following from the root. Keep the published files.v5 for committed proofs. A new build can have a different timestamp and pin.

```sh
node_modules/.bin/knolo-box build --config box.json
node_modules/.bin/knolo-box export --config box.json --out exported --scope files --license Apache-2.0
```

The configuration enables only cards/ as a files source. Skills, memory and transcript roots are empty. The pinned release was exported with @knolo/box 0.1.2. Receipt operations use @knolo/cli 6.2.11.

## Image pin

```json
{
  "sha256": "9fb34f2353cbcfb9996ebef35395948a215b3577b0c5e1e4e2449003d9e344b4",
  "stateRoot": "sha256-034577addd5f5d25dc644659199b1bbd19aae5dc8cb87136447929a351fcd2d9"
}
```

## License and provenance

Apache-2.0. See LICENSE. Mio Ripple is a project alias. OpenAI ChatGPT created and tested the pack, original rule cards, synthetic fixture, code and demo for the entrant. Dependencies are installed separately under their own licenses. No client assets or private conversations are included.

References for the underlying CSS behavior and tooling:

- [CSS Images 3, object sizing and positioning](https://www.w3.org/TR/css-images-3/#the-object-fit)
- [CSS Backgrounds 3, percentage alignment](https://www.w3.org/TR/css-backgrounds-3/#background-position)
- [Knolo sharing guide](https://github.com/HiveForensics-AI/knolo-core/blob/main/docs/guides/pack-share-mount.md)
- [Knolo receipt bundles](https://github.com/HiveForensics-AI/knolo-core/blob/main/docs/guides/receipt-bundle.md)
