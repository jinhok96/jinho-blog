"""시험 그림 3장: 같은 그림에 IPTC Digital Source Type 값만 다르게 넣음 (없음 / 생성형 AI로 편집 / AI로 생성).
Pinterest가 읽는다고 밝힌 IPTC Photo Metadata 필드를 무료 웹 도구(IPTC Get Photo Metadata)가 어떻게 보여 주는지 보려는 것.
실행: python3 -I make_fixtures.py  (exiftool 12.76 필요, 측정 보조)"""
import subprocess
from PIL import Image, ImageDraw

W, H = 1200, 800
im = Image.new('RGB', (W, H))
d = ImageDraw.Draw(im)
for y in range(H):  # 하늘 → 땅 그라데이션
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(150 + 80 * t), int(190 + 30 * t), int(235 - 120 * t)))
d.ellipse([860, 120, 1000, 260], fill=(255, 214, 120))
d.polygon([(0, 620), (300, 430), (620, 600), (900, 470), (1200, 640), (1200, 800), (0, 800)], fill=(96, 150, 104))
d.polygon([(0, 700), (420, 560), (820, 690), (1200, 600), (1200, 800), (0, 800)], fill=(70, 120, 82))
im.save('fixtures/test-photo-no-tag.jpg', quality=90)

base = 'http://cv.iptc.org/newscodes/digitalsourcetype/'
for name, term in [('test-photo-ai-edited', 'compositeWithTrainedAlgorithmicMedia'), ('test-photo-ai-generated', 'trainedAlgorithmicMedia')]:
    subprocess.run(['exiftool', '-q', '-o', f'fixtures/{name}.jpg', f'-XMP-iptcExt:DigitalSourceType={base}{term}', 'fixtures/test-photo-no-tag.jpg'], check=True)
for f in ['test-photo-no-tag', 'test-photo-ai-edited', 'test-photo-ai-generated']:
    out = subprocess.run(['exiftool', '-s', '-XMP-iptcExt:DigitalSourceType', f'fixtures/{f}.jpg'], capture_output=True, text=True).stdout.strip()
    print(f, '→', out or '(Digital Source Type 없음)')
