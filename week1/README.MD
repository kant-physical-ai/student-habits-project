과제 1 — 데이터 불러오기 및 기초 탐색
---

- 제출 방법: GitHub 저장소 링크를 제출 폼에 입력
- 핵심 목표: 제공된 데이터셋을 pandas로 불러오고, 데이터의 구조·자료형·기술통계·결측치 현황을 직접 파악한다


# 이번 과제에서 만드는 것
- 아래 동작을 하는 Python 프로그램 하나를 완성합니다.
```text
CSV 파일 불러오기
  → 데이터 구조 확인 (행/열 수, 컬럼명, 자료형)
  → 기술통계 출력 (평균, 표준편차, 최솟값, 최댓값 등)
  → 결측치 현황 파악 (컬럼별 결측치 수 및 비율)
  → NumPy로 직접 통계량 계산 및 비교
  → 탐색 결과를 터미널에 정리해서 출력
```
- 이 탐색 루틴은 과제 2~4의 뼈대가 되므로, 구조를 깔끔하게 잡는 것이 중요합니다.


# 전체 구현 흐름
- 이번 과제는 아래 순서대로 기능을 구현합니다.
```text
main()
↓
데이터 불러오기 (load_data)
↓
데이터 구조 확인 (explore_structure)
├── shape
├── dtypes
└── head
↓
기술통계 출력 (show_statistics)
↓
결측치 현황 파악 (check_missing)
├── 컬럼별 결측치 수
└── 결측치 비율 (%)
↓
NumPy 통계량 계산 (numpy_stats)
├── 평균, 표준편차, 중앙값, 최솟값, 최댓값
└── 조건 필터링 (6시간 이상 공부하는 학생 수)
↓
결과 출력 종료
```


# 이번 과제에서 구현해야 하는 함수 
- 아래 함수들을 직접 구현하며 최종적으로 main()에서 모두 연결합니다.

| 함수                  | 입력 | 출력 | 역할  |
|---------------------|----|----|-----|
|load_data()| 파일 경로(str)| DataFrame|CSV 파일을 불러와 DataFrame 반환|
|explore_structure()|DataFrame|없음 (출력)|행/열 수, 컬럼명, 자료형, 상위 5행 출력|
|show_statistics()|DataFrame|없음 (출력)|수치형 컬럼 기술통계 출력|
|check_missing()|DataFrame|dict|컬럼별 결측치 수·비율 계산 및 출력|
|numpy_stats()|DataFrame, 컬럼명(str)|없음 (출력)|NumPy로 직접 통계량 계산 및 출력|
|main()|없음|없음|위 함수를 순서대로 호출|


# directory
```text
student-habits-project/
│
├── week1/
│   └── main.py
│
└── data/
    └── student_habits.csv    # 여기에 넣으세요
```