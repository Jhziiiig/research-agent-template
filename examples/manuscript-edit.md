# Worked editorial task: add a peer section and preserve the approved introduction

The fictional author's request is to insert a numbered Related Work section between Introduction and Methods, mark the addition for review, and preserve the approved introduction exactly. The manuscript uses HTML here so the structure and the change can be checked with Python alone. The same acceptance criteria work for a typeset manuscript.

**Source and scope.** The two-section source below is the agreed starting version. Both existing sections are protected, including wording and markup. The new section supplies context about reference instruments and explains the open comparison. The source uses an ordered list for section numbering. In the destination editor, its third entry should display as Methods.

```pycon
>>> from xml.etree import ElementTree as ET
>>> intro = '<li><h2>Introduction</h2><p>A load can appear heavy when a scale has drifted.</p></li>'
>>> methods = '<li><h2>Methods</h2><p>We weighed each load on a separate reference scale.</p></li>'
>>> approved = '<ol>' + intro + methods + '</ol>'
>>> addition = ('<li class="added" style="color:darkred"><h2>Related Work</h2>'
...             '<p>A reference scale gives an independent mass for each load. '
...             'A comparison with exchanged zero readings can test whether calibration must be load specific.</p></li>')
>>> revised = approved.replace(methods, addition + methods, 1)
>>> revised.replace(addition, '', 1).encode() == approved.encode()
True
>>> sections = ET.fromstring(revised).findall('./li')
>>> [(n, section.findtext('h2')) for n, section in enumerate(sections, 1)]
[(1, 'Introduction'), (2, 'Related Work'), (3, 'Methods')]
>>> [section.findtext('h2') for section in sections if section.get('class') == 'added']
['Related Work']

```

**Author handoff.** Reading order is Introduction, Related Work, Methods. Removing exactly the addition restores every byte of the supplied source. Only the inserted section carries the review color. The example checks source and document structure. For a live submission also open the compiled or published view, check the visible heading level, color, first and last adjacent paragraphs, and any changed figure or section references. Record the preview actually seen. A screenshot alone cannot verify that a protected paragraph was preserved verbatim.
