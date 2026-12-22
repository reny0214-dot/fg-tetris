# 2022-1-OSSProj-FourGenius-6
<img alt="MIT" src ="https://img.shields.io/badge/license-MIT-salmon"> <img alt="" src ="https://img.shields.io/badge/pygame-2.0.2-lightsalmon"> <img alt="" src ="https://img.shields.io/badge/OS-ubuntu-coral"> <img alt="" src ="https://img.shields.io/badge/IDE-VSCode-indianred"><br>
Tetris made with pygame

<br>

## Developed by: CSID-DGU - "Four-Genius"
[Wonjun](https://github.com/choiwoonjun),    [Jihyun](https://github.com/graykjh),   [Jeongyoon](https://github.com/jyoon1421) ,   [Minhee](https://github.com/leeminhee119)

<br>

## FG-Tetris
<img src="https://user-images.githubusercontent.com/101505011/171846512-746c37d7-9b57-49ed-9670-635ec8e947f4.png" width="600" height="300" >

<img src="https://user-images.githubusercontent.com/101505011/171859391-984ac108-9289-4965-a6e5-f9f62727cb7b.png" width="600" height="300" >


<br>

__테트리스 게임 Pytris에 다양한 모드, 이벤트, 스킨(이미지/사운드)을 추가하여 흥미를 더한 게임__
- Easy / Hard / Multi / Training 총 4개의 모드가 있음

- Easy
<img src="https://user-images.githubusercontent.com/101505011/172138627-0f1f8e3c-409c-4135-b5c7-062615d912d8.png" width="400" height="200" >

- Hard
<img src="https://user-images.githubusercontent.com/101505011/172139194-927c7216-41a1-4c26-8e96-f8a29b59e3a9.png" width="400" height="200" >

- Multi
<img src="https://user-images.githubusercontent.com/101505011/172139527-bf5370ae-16ea-4f7e-91d3-40c62706ff23.png" width="400" height="200" >

- Training
<img src="https://user-images.githubusercontent.com/101505011/172139692-1f314047-c53c-457d-8748-cc3f098377de.png" width="400" height="200" >


## 🌐 웹에서 플레이 (Web version)
브라우저에서 바로 플레이: **https://reny0214-dot.github.io/fg-tetris/**

- [pygbag](https://github.com/pygame-web/pygbag)으로 WebAssembly 빌드하여 GitHub Pages에 자동 배포합니다 (`.github/workflows/pages.yml`).
- `tools/build_web.py`가 원본 `FG_TETRIS/`를 웹용으로 변환합니다: 게임 루프 async 변환, 이미지 캐싱, WAV→OGG 변환, 대용량 이미지 축소 (188MB → 약 29MB).
- Vercel에서도 이 레포를 Import하면 `vercel.json` 설정대로 빌드·배포됩니다.
- 첫 로딩 시 화면을 한 번 클릭해야 시작/소리가 재생됩니다 (브라우저 자동재생 정책). 웹 버전의 리더보드는 새로고침하면 초기화됩니다.

로컬 웹 빌드:
```
pip install -r tools/requirements-web.txt
python tools/build_web.py
python -m pygbag --title "FG Tetris" --ume_block 0 web   # http://localhost:8000
```

<br>

## Development Environment
- Linux/Window/Mac
- Visual studio code/Pycharm
- Version Control : Git/Github

<br>

## Major Change
- Screen 디자인 변경 및 GUI 버그 수정
- Hard/Multi 모드 추가
- Training 모드 추가
- Setting 기능 추가

<br>

## TO RUN THIS GAME
```
sudo apt install python3-pip
pip3 install pygame
cd 2022-1-OSSProj-FourGenius-6/FG_TETRIS
python FG_TETRIS.py
```
<br>

## How to Play
<img src = "https://user-images.githubusercontent.com/101505011/171845630-ba50eed2-e21a-4ab2-a97e-d7db46d115da.png" width="800" height="400">
<br>


<br>

## Credits:
- __Base Source__ (MIT License): https://github.com/injekim/PYTRIS
- __Background images__ (Pixabay License): https://pixabay.com/ko/photos/%EA%B1%B4%EB%AC%BC-%EC%A7%80%ED%8F%89%EC%84%A0-%EB%8F%84%EC%8B%9C-%EB%8F%84%EC%8B%9C-%ED%92%8D%EA%B2%BD-1850129/
- __Sounds__ (Free License): https://www.bensound.com/

<br>

## References:
- http://www.pygame.org/docs
- https://github.com/CSID-DGU/2020-2-OSSP-CP-17woljang-9
- https://github.com/CSID-DGU/2020-1-OSSP1-OpenMind-1
- https://github.com/CSID-DGU/2021-1-OSSPC-Pint-9
- https://github.com/CSID-DGU/2021-1-OSSPC-WelcomeOS-1
- https://github.com/CSID-DGU/2019-2-OSSPC-OS-3
- https://github.com/CSID-DGU/2021-2-OSSProj-TwoSeokTwoJoo-3
