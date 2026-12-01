<div align="center">

🌙

# data-analysis-4

<sub><i>fog over the sensors, light under the pattern</i></sub>

<br>

![python](https://img.shields.io/badge/-Python-164A5B?style=flat-square)
![numpy](https://img.shields.io/badge/-NumPy-B39DDB?style=flat-square)
![status](https://img.shields.io/badge/-학습용-0D1117?style=flat-square)

</div>

<br>

---

### 소개

파이썬 기초 문법에서 시작해 `csv`와 `NumPy`로 제조 현장의 센서 데이터를 읽는 법을 조용히 쌓아가는 학습 저장소입니다.
열처리, 공작기계(MCT), 다이캐스팅, 유압 쿨러, ICT 검사, 터보팬 엔진(CMAPSS) — 안개처럼 흩어진 숫자들 속에서 패턴과 이상치를 찾아가는 연습입니다.

<br>

### 폴더 구조

```
data-analysis-4/
├── 01_데이터분석이란.py              데이터 분석 개요 · 출력 포맷팅(f-string)
├── 02_Numpy_배열과_묶음계산.py       NumPy 배열 · 벡터 연산
├── 03_Numpy_센서데이터와_이상탐지.py  센서 데이터 이상탐지
├── practice.py                      파이썬 기초 문법 연습
├── data/                            실습용 샘플 데이터(csv)
└── 실습/                            날짜별 수업 실습 코드
```

<br>

### 학습 내용

| 파일 | 주제 | 다루는 데이터 |
|:--|:--|:--|
| `01_데이터분석이란.py` | 데이터 분석을 왜 배우는가, 숫자 출력 포맷팅 | 열처리 공정 |
| `02_Numpy_배열과_묶음계산.py` | NumPy 배열, 묶음(벡터) 연산 | MCT 공작기계 공구 |
| `03_Numpy_센서데이터와_이상탐지.py` | 센서 데이터 기반 이상탐지 | 다이캐스팅, 유압 쿨러 |
| `practice.py` | 변수·형변환 등 기초 문법 | – |
| `실습/*.py` | 수업 날짜별 종합 실습 | 수업 진도별 |

<br>

### 데이터셋

| 파일 | 설명 |
|:--|:--|
| `08_press*.csv` | 프레스 공정 압력 |
| `09_ict_inspection.csv` | ICT(회로) 검사 |
| `10_mct_tool.csv` | MCT 공작기계 공구 |
| `11_diecasting_series.csv` | 다이캐스팅 공정 시계열 |
| `11_hydraulic_cooler.csv` | 유압 쿨러 센서 |
| `17_열처리*.csv` | 열처리 공정 |
| `20_cmapss_fd001_sample.csv` | NASA CMAPSS 터보팬 엔진 고장 샘플 |

<sub>모두 실습용 샘플이며 실제 설비 데이터가 아닙니다.</sub>

<br>

### 실행

```bash
pip install numpy
python 01_데이터분석이란.py
```

각 파일은 자기 위치 기준으로 `data/`를 찾으므로, 파일이 있는 폴더에서 실행하면 됩니다.

<br>

<div align="center">
<sub>stay curious · think deeply · keep evolving</sub>
</div>
