FrameFit / Cover geometry

For object-fit cover, the same scale s applies on both axes. Use the larger of box width / source width and box height / source height. Consider each axis separately. Let B be box length, E = s times source length minus B, and [a,b] the source interval. With CSS object-position fraction p from 0 to 1, the projected interval is [s*a - p*E, s*b - p*E]. Positive p slides the image toward the leading edge.

If E is zero the subject cannot move on this axis. Test the projected edges directly against the safe strip. A taller image cannot fix a horizontal fixed-axis collision unless the effective aspect ratio or layout changes. Report the failed axis. Do not divide by zero.
