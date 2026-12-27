FrameFit / Bounds intake

Require a positive, already oriented raster size and the smallest enclosing source rectangle of every must-keep feature. Measure edges from the upper left, including the far edge as a boundary. Use the same orientation and asset at every breakpoint. Never infer the subject from the image center. A point cannot stand in for a whole wordmark.

For each layout measure the actual CSS content box. Reserve overlay strips and a deliberate rasterization buffer as left, top, right, bottom insets in CSS pixels. A floating badge can be conservatively enclosed by a strip. If the result is impossible, revisit that approximation before requesting new art. Ask for missing measurements. Reject inverted boxes, duplicate layout names and insets that consume the whole frame.
