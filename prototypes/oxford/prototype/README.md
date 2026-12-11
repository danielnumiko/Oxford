# Clickable prototype

The same five GAR pages as the canvas boards, written as ordinary HTML
documents and framed at 1920x1080 so the journey is walked at the size it
was designed for rather than scrolled as one long image.

Built by `../build/proto_build.py` from `../build/gar2.py`: one source, so
the boards and the prototype cannot drift.

    python3 -I tools/proto_build.py

`index.html` holds the viewport shell. It scales a 1920x1080 stage to fit
the window and loads each page into it, with Back and Start over, and the
page's own title in the bar.

The journey: course page -> finder -> project, collection -> project, and
Research projects in the breadcrumb back to the finder. A closed project in
a listing goes to the closed board, so the dead end is reachable.

Published at https://claude.ai/artifact/Kg5Hoqn6qUeazD6GnJeGwa
