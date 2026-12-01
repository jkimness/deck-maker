#!/bin/zsh
# index.html 과 배포용 dist 를 만든다.
cd "$(dirname "$0")" || exit 1
python3 gen.py >/dev/null && cat src/head.html src/slides.html src/tail.html > index.html
mkdir -p dist/assets && cp index.html dist/ && for f in assets/*(N); do cp "$f" dist/assets/; done
echo "slides: $(grep -c '<section' index.html)"
LC_ALL=en_US.UTF-8 grep -n '[—–·「」『』]' src/slides.html || echo "no banned characters"
