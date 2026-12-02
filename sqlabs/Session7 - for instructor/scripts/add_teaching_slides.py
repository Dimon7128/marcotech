#!/usr/bin/env python3
"""Add objectives/questions to the working PPTX while preserving its existing slides.

Run: python scripts/add_teaching_slides.py --input output/Session7.pptx
The additions are authored in slides/session7_teaching_additions.json.
Repeated runs replace this script's marked additions instead of duplicating them.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile
from zipfile import ZipFile

from pptx import Presentation
from pptx.enum.shapes import MSO_CONNECTOR
from pptx.util import Inches, Pt

import build_presentation as style

ROOT = Path(__file__).resolve().parents[1]


def shape_named(slide, name):
    return next((shape for shape in slide.shapes if shape.name == name), None)


def title(slide):
    shape = shape_named(slide, 'Title')
    return shape.text if shape is not None else ''


def teaching_id(slide):
    return next((shape.name.removeprefix('Teaching::') for shape in slide.shapes
                 if shape.name.startswith('Teaching::')), None)


def part_number(slide):
    shape = shape_named(slide, 'Part marker')
    match = re.search(r'Part (\d+)/5', shape.text) if shape is not None else None
    return int(match.group(1)) if match else None


def set_text(shape, text):
    """Keep the existing text box, alignment and first run's font formatting."""
    if shape is None:
        raise ValueError('Required named text shape is missing.')
    frame = shape.text_frame
    paragraph = frame.paragraphs[0]
    run = paragraph.runs[0] if paragraph.runs else paragraph.add_run()
    run.text = str(text)
    for extra in list(paragraph.runs)[1:]:
        paragraph._p.remove(extra._r)
    for extra in list(frame.paragraphs)[1:]:
        frame._txBody.remove(extra._p)


def new_slide(deck, item):
    slide = deck.slides.add_slide(deck.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = style.rgb(style.WHITE)
    style.textbox(slide.shapes, item['title'], style.LEFT, .58, style.RIGHT-style.LEFT, 1.1,
                  size=40, font='Aptos Display', bold=True, name='Title')
    accent = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,
        Inches(style.LEFT), Inches(1.68), Inches(style.LEFT+.65), Inches(1.68))
    accent.name = 'Title accent'
    accent.line.color.rgb = style.rgb(style.GREEN)
    accent.line.width = Pt(2.5)
    style.textbox(slide.shapes, f'Part {item["part"]}/5', 10.7, .17, 1.9, .26,
                  size=13, color=style.MUTED, align='right', name='Part marker')
    style.textbox(slide.shapes, '0', 12.05, 7.06, .55, .25,
                  size=13, color=style.MUTED, align='right', name='Slide number')
    # A manually added cover can use a notes master without a body placeholder.
    # Create a native notes body when that master is inherited by a new slide.
    if slide.notes_slide.notes_placeholder is None:
        shapes = slide.notes_slide.shapes
        shapes._spTree.add_placeholder(shapes._next_shape_id, 'Notes body',
                                      style.PP_PLACEHOLDER.BODY, 'horz', 'full', 13)
    style.add_notes(slide, item['notes'], 0)
    return slide


def objective_slide(deck, item):
    slide = new_slide(deck, item)
    assert 2 <= len(item['goals']) <= 3
    style.textbox(slide.shapes, 'Objectives', style.LEFT, 2.05, 11.8, .45,
                  size=24, color=style.GREEN, bold=True, name='Teaching::'+item['id'])
    for index, goal in enumerate(item['goals']):
        y = 2.72 + index*1.16
        style.panel(slide.shapes, style.LEFT, y+.05, .52, .52,
                    fill=style.PALE, line=style.GREEN, name='Objective number panel')
        style.textbox(slide.shapes, str(index+1), style.LEFT, y+.05, .52, .52,
                      size=24, color=style.GREEN, bold=True, align='center',
                      vertical='middle', name=f'Content::objective-number-{index+1}')
        style.textbox(slide.shapes, goal, 1.5, y, 11.05, 1.0,
                      size=31, name=f'Content::objective-{index+1}')
    return slide


def question_slide(deck, item):
    slide = new_slide(deck, item)
    style.textbox(slide.shapes, 'Discuss for 30 seconds', style.LEFT, 2.08, 11.8, .48,
                  size=24, color=style.GREEN, bold=True, name='Teaching::'+item['id'])
    style.textbox(slide.shapes, item['question'], style.LEFT, 2.9, 11.8, 1.8,
                  size=36, name='Content::question')
    style.textbox(slide.shapes, item['prompt'], style.LEFT, 5.3, 11.8, 1.0,
                  size=28, color=style.GREEN, name='Content::discussion-prompt')
    return slide


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=ROOT/'output/Session7.pptx')
    parser.add_argument('--source', type=Path, default=ROOT/'slides/session7_teaching_additions.json')
    parser.add_argument('--report', type=Path, default=ROOT/'output/qa/session7-teaching/changes.json')
    args = parser.parse_args()
    target = args.input.resolve()
    source = json.loads(args.source.read_text(encoding='utf-8'))
    deck = Presentation(target)
    original_hash = hashlib.sha256(target.read_bytes()).hexdigest()
    cover_xml = deck.slides[0]._element.xml
    added_ids = {item['id'] for item in source['objectives']+source['questions']}
    # Remove only additions owned by this source, keeping the user's other slides.
    for index in reversed(range(len(deck.slides))):
        slide = deck.slides[index]
        if teaching_id(slide) in added_ids:
            element = deck.slides._sldIdLst[index]
            deck.part.drop_rel(element.rId)
            deck.slides._sldIdLst.remove(element)
    # Loading a manually reordered deck gives parts names based on that order.
    # Compact the retained names before add_slide allocates slide42.xml, etc.
    deck.part.rename_slide_parts([element.rId for element in deck.slides._sldIdLst])
    originals = list(deck.slides)
    original_ids = [slide.slide_id for slide in originals]
    patched = []
    for patch in source['patches']:
        candidates = [slide for slide in originals if title(slide) in {patch['before_title'],patch['title']}]
        if len(candidates) != 1:
            raise ValueError(f'Expected one slide for {patch["before_title"]!r}, found {len(candidates)}.')
        slide = candidates[0]
        set_text(shape_named(slide,'Title'), patch['title'])
        for index, line in enumerate(patch.get('lines',[]),1):
            set_text(shape_named(slide,f'Content::statement-{index}'),line)
        if 'guide' in patch:
            set_text(shape_named(slide,'Content::lab-guide'),patch['guide'])
        if 'notes' in patch:
            style.add_notes(slide,patch['notes'])
        patched.append(patch['title'])
    by_part = {item['part']:item for item in source['objectives']}
    seen_parts = set()
    used_questions = set()
    ordered_ids = []
    final_slides = []
    for slide in originals:
        part = part_number(slide)
        if part is not None and part not in seen_parts:
            opener = objective_slide(deck,by_part[part])
            ordered_ids.append(opener.slide_id)
            final_slides.append(opener)
            seen_parts.add(part)
        ordered_ids.append(slide.slide_id)
        final_slides.append(slide)
        for item in source['questions']:
            if title(slide) in {item['after_title'],*item.get('anchor_aliases',[])}:
                question = question_slide(deck,item)
                ordered_ids.append(question.slide_id)
                final_slides.append(question)
                used_questions.add(item['id'])
    assert seen_parts == set(by_part)
    assert used_questions == {item['id'] for item in source['questions']}
    elements = {element.id:element for element in deck.slides._sldIdLst}
    assert len(ordered_ids) == len(set(ordered_ids)) == len(elements)
    for element in list(deck.slides._sldIdLst):
        deck.slides._sldIdLst.remove(element)
    for slide_id in ordered_ids:
        deck.slides._sldIdLst.append(elements[slide_id])
    number = 0
    for slide in final_slides:
        if part_number(slide) is None:
            continue  # Preserve the original unnumbered cover.
        number += 1
        set_text(shape_named(slide,'Slide number'),number)
        if slide.has_notes_slide:
            for shape in slide.notes_slide.shapes:
                if shape.name == 'Notes page number':
                    set_text(shape,number)
    assert cover_xml == deck.slides[0]._element.xml
    assert [slide.slide_id for slide in deck.slides if teaching_id(slide) not in added_ids] == original_ids
    backup = Path(tempfile.mkdtemp(prefix='session7-before-teaching-slides-'))/target.name
    shutil.copy2(target,backup)
    with tempfile.NamedTemporaryFile(suffix='.pptx',dir=target.parent,delete=False) as handle:
        temporary = Path(handle.name)
    try:
        deck.save(temporary)
        with ZipFile(temporary) as archive:
            assert len(archive.namelist()) == len(set(archive.namelist())), 'Duplicate package part names'
            assert archive.testzip() is None
        assert len(Presentation(temporary).slides) == len(originals)+len(added_ids)
        shutil.copymode(target,temporary)
        temporary.replace(target)
    finally:
        temporary.unlink(missing_ok=True)
    report = {
        'status':'PASS','date':source['date'],
        'target':str(target.relative_to(ROOT)) if target.is_relative_to(ROOT) else str(target),
        'original_slides_preserved':len(originals),'final_slides':len(deck.slides),
        'objectives_slides':len(source['objectives']),'question_slides':len(source['questions']),
        'patched_practice_slides':patched,'original_sha256':original_hash,
        'updated_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
        'cover_preserved':True,'backup':str(backup),
        'new_slides':[{ 'id':teaching_id(slide),'position':index,
                       'title':title(slide),'part':part_number(slide)}
                      for index,slide in enumerate(deck.slides,1) if teaching_id(slide)]
    }
    args.report.parent.mkdir(parents=True,exist_ok=True)
    args.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'Updated {target}: {len(originals)} existing slides + {len(added_ids)} additions = {len(deck.slides)} slides.')
    print(f'Added {len(source["objectives"])} part objectives slides and {len(source["questions"])} short discussion slides with Hebrew notes.')
    print('Backup:',backup)


if __name__ == '__main__':
    main()
