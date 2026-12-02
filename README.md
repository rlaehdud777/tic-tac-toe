# 삼목 (Tic-tac-toe)

Python/Tkinter 기반 3×3 삼목 데스크톱 게임입니다. Windows 11 스타일을 참고한 가벼운 UI와 로컬 대전을 제공합니다.

## 기능

- **2인 대전:** 한 기기에서 번갈아 두는 로컬 대전.
- **AI 대전:** 쉬움(무작위), 보통(즉시 승리·방어 후 무작위), 어려움(완벽한 Minimax).
- X/O 선공 선택, 차례/승패/무승부 표시, 승리 칸 강조 및 가독성 있는 격자선.
- 새 게임과 세션 전적(X 승, O 승, 무승부), 전적 초기화.
- 키보드: 숫자패드 1–9로 칸 선택, 방향키로 선택 이동, Enter로 착수, R로 새 게임.

온라인 멀티플레이, 4×4/오목, 효과음, 테마 변경은 후속 범위입니다.

## 요구 사항

- Windows 11
- Tkinter가 포함된 Python 3.10 이상
- 추가 패키지 불필요

## 실행

저장소 루트에서 실행합니다.

```powershell
python -m tic_tac_toe.app
```

## 테스트

Python 표준 라이브러리 `unittest`를 사용합니다.

```powershell
python -m unittest discover -s tests -v
```
