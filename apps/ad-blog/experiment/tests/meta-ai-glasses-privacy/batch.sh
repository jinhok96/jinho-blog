#!/bin/bash
# 도움말·약관 사본 저장 (render.cjs). 실행: bash batch.sh
cd "$(dirname "$0")"
while read -r name url; do [ -z "$name" ] && continue; node render.cjs "$url" "source-$name.txt" --links "links-$name.tsv" & while [ "$(jobs -rp | wc -l)" -ge 3 ]; do wait -n; done; done <<'L'
help-voice-log https://www.meta.com/help/ai-glasses/1129552064459382/
help-cloud-media https://www.meta.com/help/ai-glasses/734190441863923/
help-media-storage https://www.meta.com/help/ai-glasses/1427588664906909/
help-see https://www.meta.com/help/ai-glasses/718045509827730/
help-live-ai https://www.meta.com/help/ai-glasses/894093646030348/
help-without-hey https://www.meta.com/help/ai-glasses/899314785056676/
help-memory https://www.meta.com/help/ai-glasses/1781384439575979/
help-use-meta-ai https://www.meta.com/help/ai-glasses/977597606858973/
help-learn-meta-ai https://www.meta.com/help/ai-glasses/326686793146045/
help-location https://www.meta.com/help/ai-glasses/265581062369977/
help-capture https://www.meta.com/help/ai-glasses/272319252352130/
help-auto-import https://www.meta.com/help/ai-glasses/1510723473009423/
help-autocapture https://www.meta.com/help/ai-glasses/1824727564872648/
help-translation https://www.meta.com/help/ai-glasses/955732293123641/
help-notification-led https://www.meta.com/help/ai-glasses/757215899749677/
help-on-off https://www.meta.com/help/ai-glasses/220804684309502/
help-factory-reset https://www.meta.com/help/ai-glasses/814846737027479/
help-calendar https://www.meta.com/help/ai-glasses/1468274331180316/
help-captions https://www.meta.com/help/ai-glasses/23879220601763496/
help-conversation-focus https://www.meta.com/help/ai-glasses/1660846264628288/
help-early-access https://www.meta.com/help/ai-glasses/391918083181734/
help-touchpad https://www.meta.com/help/ai-glasses/38451597954487814/
mpt-privacy-policy https://www.meta.com/legal/privacy-policy/
legal-us-regional https://www.meta.com/legal/united-states/
legal-custom-name https://www.meta.com/legal/ai-glasses/custom-name-privacy-notice/
L
wait
