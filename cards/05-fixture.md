FrameFit / Split rails

A 1600 by 900 photo has a protected label from (1000,270) to (1320,630). Two 600 by 900 cards differ only in their overlays. The left rail consumes 60 pixels on the first card. The right rail consumes 240 pixels on the second. The image overflows by 1000 pixels horizontally and zero vertically.

The first x window is 72% through 94%. The second is 96% through 100%. At 95% the left card loses 10 pixels of label to its rail and the right card loses 10 pixels too. Use separate positions of 83% and 98%, with y at 50%. Shrinking the right rail to 220 pixels instead admits exactly one common x position at 94%. Test this boundary before telling a designer the artwork must change.
