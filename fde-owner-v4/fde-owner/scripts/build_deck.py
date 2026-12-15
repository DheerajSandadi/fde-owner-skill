#!/usr/bin/env python3
"""Local JSON-to-PPTX builder. No network calls or application execution."""
import argparse
import json
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spec', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--no-notes', action='store_true')
    args = parser.parse_args()
    if args.output.suffix.lower() != '.pptx' or args.output.exists():
        parser.error('Use a new .pptx output filename; no overwrites.')
    if not args.output.parent.is_dir():
        parser.error('Output parent must already exist and be approved.')
    if args.spec.stat().st_size > 2_000_000:
        parser.error('Spec exceeds 2 MB.')
    spec = json.loads(args.spec.read_text(encoding='utf-8'))
    try:
        from pptx import Presentation
        from pptx.util import Inches, Pt
        from pptx.dml.color import RGBColor
        from pptx.enum.shapes import MSO_SHAPE
        from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
        from PIL import Image
    except ImportError:
        parser.error('Approved python-pptx installation unavailable. Use Markdown fallback; do not auto-install.')

    def text(value, limit, label, required=True):
        if not isinstance(value, str) or len(value) > limit or (required and not value.strip()):
            raise ValueError(f'{label}: expected text, maximum {limit} characters.')
        return value

    def items(value, low, high, limit, label):
        if not isinstance(value, list) or not low <= len(value) <= high:
            raise ValueError(f'{label}: expected {low}–{high} items.')
        return [text(x, limit, label) for x in value]

    slides = spec['slides']
    if not isinstance(slides, list) or not 1 <= len(slides) <= 60:
        raise ValueError('Expected 1–60 slides.')
    text(spec['title'], 75, 'deck title')
    base = args.spec.resolve().parent
    images = {}
    for n, slide in enumerate(slides, 1):
        text(slide['title'], 75, f'slide {n} title')
        text(slide['notes'], 12000, f'slide {n} notes')
        layout = slide.get('layout', 'bullets')
        text(slide.get('caption', ''), 110, 'caption', False)
        if layout == 'title':
            text(slide.get('subtitle', ''), 110, 'subtitle', False)
        elif layout == 'bullets':
            items(slide['bullets'], 1, 5, 95, 'bullets')
        elif layout == 'flow':
            items(slide['steps'], 2, 5, 32, 'flow steps')
        elif layout == 'compare':
            cols = slide['columns']
            if not isinstance(cols, list) or len(cols) != 2:
                raise ValueError('Compare needs exactly two columns.')
            for col in cols:
                text(col['heading'], 40, 'column heading')
                items(col['bullets'], 1, 3, 65, 'column bullets')
        elif layout == 'image':
            rel = Path(slide['image'])
            p = (base / rel).resolve()
            if rel.is_absolute() or base not in p.parents or p.suffix.lower() not in ('.png', '.jpg', '.jpeg'):
                raise ValueError('Image must be a local PNG/JPEG within the spec directory.')
            if p.stat().st_size > 20_000_000:
                raise ValueError('Image exceeds 20 MB.')
            with Image.open(p) as im:
                if im.format not in ('PNG', 'JPEG') or im.width * im.height > 30_000_000:
                    raise ValueError('Image format or dimensions unsupported.')
                images[n] = (p, im.width, im.height)
        else:
            raise ValueError(f'Unknown layout: {layout}')

    prs = Presentation()
    prs.slide_width = Inches(13.3333)
    prs.slide_height = Inches(7.5)
    prs.core_properties.title = spec['title']
    prs.core_properties.author = 'FDE Owner'
    prs.core_properties.subject = 'Meeting presentation'
    navy, ink, muted, accent, pale, white = ('18334A', '20394C', '506779', '087E82', 'EAF4F3', 'FFFFFF')

    def rgb(hexstr):
        return RGBColor.from_string(hexstr)

    def box(s, x, y, w, h, fill, kind=MSO_SHAPE.RECTANGLE):
        shape = s.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
        shape.fill.solid(); shape.fill.fore_color.rgb = rgb(fill)
        shape.line.fill.background()
        return shape

    def label(s, value, x, y, w, h, size=24, color=ink, bold=False, center=False):
        shape = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = shape.text_frame; tf.clear(); tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]; p.text = value
        p.alignment = PP_ALIGN.CENTER if center else PP_ALIGN.LEFT
        p.font.name = 'Arial'; p.font.size = Pt(size); p.font.bold = bold; p.font.color.rgb = rgb(color)
        return shape

    for n, d in enumerate(slides, 1):
        s = prs.slides.add_slide(prs.slide_layouts[6])
        layout = d.get('layout', 'bullets')
        bg = s.background.fill; bg.solid(); bg.fore_color.rgb = rgb(navy if layout == 'title' else white)
        if layout == 'title':
            box(s, .85, 1.35, 1.15, .10, '54D4C9')
            label(s, d['title'], .85, 1.8, 11.5, 2.4, 42, white, True)
            label(s, d.get('subtitle', spec.get('subtitle', '')), .85, 4.35, 11.3, 1.1, 24, 'C8E5E5')
        else:
            box(s, 0, 0, .15, 7.5, accent)
            label(s, d['title'], .65, .35, 12.0, 1.12, 30, navy, True)
            box(s, .65, 1.52, 12, .025, 'BFD8D8')
            if layout == 'bullets':
                for i, item in enumerate(d['bullets']):
                    y = 1.8 + i * .91
                    box(s, .82, y+.31, .14, .14, accent, MSO_SHAPE.OVAL)
                    label(s, item, 1.2, y, 11.1, .78, 24)
            elif layout == 'flow':
                count = len(d['steps']); w = (11.8 - (count-1)*.33)/count
                for i, step in enumerate(d['steps']):
                    x = .76+i*(w+.33)
                    box(s, x, 2.28, w, 2.35, pale, MSO_SHAPE.ROUNDED_RECTANGLE)
                    label(s, str(i+1), x+.10, 2.42, w-.2, .40, 17, accent, True, True)
                    label(s, step, x+.12, 2.94, w-.24, 1.35, 19, ink, True, True)
                    if i < count-1:
                        box(s, x+w+.04, 3.24, .25, .35, accent, MSO_SHAPE.RIGHT_ARROW)
            elif layout == 'compare':
                for i, col in enumerate(d['columns']):
                    x = .75 + i*6.0
                    box(s, x, 1.82, 5.8, 4.65, pale, MSO_SHAPE.ROUNDED_RECTANGLE)
                    label(s, col['heading'], x+.28, 2.02, 5.24, .9, 23, navy, True)
                    for j, item in enumerate(col['bullets']):
                        label(s, '• '+item, x+.28, 3.0+j*1.00, 5.22, .89, 19)
            elif layout == 'image':
                p, iw, ih = images[n]; scale = min(11.8/iw, 4.65/ih)
                w, h = iw*scale, ih*scale
                s.shapes.add_picture(str(p), Inches((13.3333-w)/2), Inches(1.7+(4.65-h)/2), width=Inches(w), height=Inches(h))
            label(s, d.get('caption', ''), .75, 6.52, 11.8, .36, 13, muted)
        label(s, f'{n:02d} / {len(slides):02d}', 11.6, 7.02, 1.0, .24, 11, 'C8E5E5' if layout == 'title' else muted, center=True)
        if not args.no_notes:
            frame = s.notes_slide.notes_text_frame
            if frame is None:
                raise RuntimeError('Notes placeholder unavailable.')
            frame.text = d['notes']
    # Exclusive creation ensures existing files are not overwritten.
    with args.output.open('xb') as f:
        prs.save(f)
    print(f'Created {len(slides)} slides: {args.output} (speaker notes: {not args.no_notes})')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError, TypeError) as exc:
        sys.exit(f'Build failed: {exc}')
