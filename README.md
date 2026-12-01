# deck-maker

HTML 발표 덱을 만드는 Claude 스킬. 제이킴모건 (@jkimmorgan) 이 강연 덱을 만들며 쌓은 규칙, 장 패턴, 모션, 차트, 바로 쓰는 스타터 덱을 담았다.

- 1600x900 무대, 정적 HTML 한 장. 키보드와 클릭으로 넘기고, G 로 한눈에 보기, 인쇄하면 PDF.
- 기본 색은 네이비 (흰 바탕, 네이비 #0B1F33, 파랑 강조 #1F4FD8), 글꼴은 Pretendard.
- 한 장 한 주인공, 글머리 본문 금지, 글자 크기 다섯 단계, 강조색은 한 장에 한 군데.
- 모션: 클릭 단계, 카운트업, 선 그리기, 막대 자라기, 도넛, 막힘과 열림 애니메이션 등 23가지.

## 설치 (Claude Code)

```bash
git clone https://github.com/jkimness/deck-maker.git
```

```bash
mkdir -p ~/.claude/skills && cp -r deck-maker/deck-maker ~/.claude/skills/
```

그다음 Claude Code 에서 "덱 만들어", "발표 자료 만들어 줘" 처럼 말하면 스킬이 쓰인다.

## 스킬 없이 스타터만 쓰기

```bash
cp -r deck-maker/deck-maker/assets/starter my-deck && cd my-deck && ./build.sh && open index.html
```

`gen.py` 의 `T` (덱 이름) 와 `o` 목록 (장) 을 바꾸고 `./build.sh` 를 다시 돌린다. `build.sh` 는 zsh, 장 생성은 Python 3. 배포는 `dist/` 폴더를 정적 호스팅 (Vercel, Netlify, GitHub Pages) 에 올리면 된다.

키: → 또는 스페이스 다음, ← 이전, G 한눈에 보기, F 전체 화면, R 지금 장 다시 보기.

## 파일

| 파일 | 내용 |
|---|---|
| `deck-maker/SKILL.md` | 스토리라인 틀, 장 규칙, 색과 글꼴, 카피 규칙, 검수 순서 |
| `deck-maker/references/slide-patterns.md` | 장 패턴 표 (언제, 구성, 글자 수 상한) |
| `deck-maker/references/motion.md` | 모션 엔진, 곡선과 시간 표, 기법 23가지 |
| `deck-maker/references/charts.md` | 차트 고르기와 규칙, 함수 쓰는 법 |
| `deck-maker/references/icons-media.md` | 아이콘, 로고, 목업, 영상 칸, QR |
| `deck-maker/assets/patterns.html` | 패턴 견본 덱 (열어서 G) |
| `deck-maker/assets/starter/` | 바로 쓰는 덱 뼈대 (gen.py, build.sh, src) |
