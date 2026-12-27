FrameFit / Shared crop window

For each moving axis, overflow E is positive. With scaled subject edges A and D, box size B and near and far insets N and F, solve D - p*E <= B - F and A - p*E >= N. The legal window is [ (D - B + F) / E, (A - N) / E ] intersected with [0,1]. Touching the safe boundary counts. Empty means a recrop, new asset or layout change is needed for this view.

A shared crop across layouts takes the largest lower bound and smallest upper bound, separately for x and y. Keep the layout names that set those bounds. If every view works alone but the intersection is empty, switch positions by layout. An average of valid positions can fail both views.
