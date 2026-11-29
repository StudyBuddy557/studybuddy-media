"""Build a week of StudyBuddy Facebook posts from weeks/<week>/week.json.

Usage: python3 tools/make_week.py weeks/2026-w51
Writes posts.md and 1080x1080 PNGs into that folder. Needs Pillow.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
BG = (16, 27, 46); TEAL = (45, 196, 178); BORDER = (60, 80, 110)
YEL = (255, 205, 102); WHITE = (255, 255, 255); MUTED = (190, 200, 215)
W = 1080; L = 83; R = 997
RAW = 'https://raw.githubusercontent.com/StudyBuddy557/studybuddy-media/main/'
NBSP = ' '

def font(weight, size):
    return ImageFont.truetype(os.path.join(FONTS, f'Inter-{weight}.otf'), size)

def wrap(d, text, f, width):
    lines, cur = [], ''
    for w in text.split(' '):
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def base(chip):
    im = Image.new('RGB', (W, W), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 14], fill=TEAL)
    d.text((L, 82), 'StudyBuddy', font=font('Bold', 34), fill=WHITE)
    cf = font('SemiBold', 28); tw = d.textlength(chip, font=cf)
    d.rounded_rectangle([R - tw - 40, 73, R, 124], radius=26, outline=TEAL, width=3)
    d.text((R - tw - 20, 83), chip, font=cf, fill=TEAL)
    return im, d

def pill(d, text, y=900):
    pf = font('Bold', 40); tw = d.textlength(text, font=pf); x0 = (W - tw) / 2 - 50
    d.rounded_rectangle([x0, y, x0 + tw + 100, y + 110], radius=55, fill=YEL)
    d.text((W / 2, y + 55), text, font=pf, fill=BG, anchor='mm')

def question_img(path, p):
    # Try sizes from large to small until everything fits above the footer.
    for qs, osz in [(50, 38), (46, 36), (44, 34), (40, 32), (36, 30)]:
        im, d = base(p['chip'])
        qf = font('Bold', qs); y = 200
        for ln in wrap(d, p['image_question'], qf, R - L):
            d.text((L, y), ln.replace(NBSP, ' '), font=qf, fill=WHITE); y += int(qs * 1.28)
        y += 28
        of = font('Regular', osz); lh = int(osz * 1.3)
        for letter, o in zip('ABCD', p['options']):
            lines = wrap(d, f'{letter})  {o}', of, R - L - 60); h = len(lines) * lh + 34
            d.rounded_rectangle([L, y, R, y + h], radius=14, outline=BORDER, width=3)
            ty = y + 16
            for ln in lines:
                d.text((L + 30, ty), ln.replace(NBSP, ' '), font=of, fill=WHITE); ty += lh
            y += h + 18
        if y < 850:
            break
    else:
        sys.exit(f'{path}: question too long for the image, shorten it')
    d.text((W / 2, 868), 'Comment your answer. Answer in the comments.', font=font('Regular', 30), fill=MUTED, anchor='mm')
    pill(d, 'studybuddy.live')
    im.save(path)

def invite_img(path, p):
    im, d = base(p['chip'])
    d.text((L, 340), p['title'], font=font('Bold', 84), fill=WHITE)
    y = 470; bf = font('Regular', 42)
    for b in p['bullets']:
        d.ellipse([L, y + 12, L + 24, y + 36], fill=TEAL); d.text((L + 46, y), b, font=bf, fill=WHITE); y += 84
    pill(d, p.get('pill', 'studybuddy.live'))
    im.save(path)

def check_copy(text, where):
    bad = [c for c in ('—', '–') if c in text]
    if bad:
        sys.exit(f'{where}: dash character found, rewrite without it')

def main(folder):
    spec = json.load(open(os.path.join(folder, 'week.json')))
    week = os.path.basename(folder.rstrip('/'))
    out = [f"# Facebook Page week of {spec['week_of']} ({week}): finished drafts, not scheduled", '',
           'Times: 7:00 PM Eastern, Monday to Friday. Public, no boost. No link in any post body; the answer and the tracked link go in the first comment, posted as the Page.',
           f'Images: {RAW}weeks/{week}/<file>', '']
    for i, p in enumerate(spec['posts'], 1):
        fn = f"{i}-{p['slug']}.png"
        path = os.path.join(folder, fn)
        if p['type'] == 'question':
            question_img(path, p)
            body = p['post_question'] + '\n\n' + '\n'.join(f'{l}) {o.replace(NBSP, " ")}' for l, o in zip('ABCD', p['options'])) + '\n\n' + p['cta']
        else:
            invite_img(path, p)
            body = p['post']
        comment = p['first_comment'] + '\n' + p['link']
        check_copy(body + comment, fn)
        out += [f"## {i}. {p['day']}: {p['label']}", f'Image: {fn}', '', 'Post:', body, '', 'First comment:', comment, '']
    open(os.path.join(folder, 'posts.md'), 'w').write('\n'.join(out))
    print('wrote', folder)

if __name__ == '__main__':
    main(sys.argv[1])
