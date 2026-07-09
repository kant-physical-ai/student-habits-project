import sys
import os
import pandas as pd
import numpy as np
import matplotlib
import sklearn


def version_check():
    print('============ version_check')
    print(pd.__version__)        # 예: 2.1.0
    print(np.__version__)        # 예: 1.26.0
    print(matplotlib.__version__) # 예: 3.8.0
    print(sklearn.__version__)   # 예: 1.3.0


# 데이터 불러오기
"""
구현 요건:
파일 경로를 인자로 받아 DataFrame을 반환합니다
파일이 존재하지 않을 경우 안내 메시지를 출력하고 프로그램을 종료합니다
불러오기 성공 시 "데이터 로드 완료: 행 수 × 열 수" 형태로 출력합니다
"""
def load_data(csvFilePath: str) -> pd.DataFrame:
    print('============ load_data')
    if not os.path.exists(csvFilePath):
        raise FileNotFoundError(f"The file {csvFilePath} does not exist.")

    print(f"load_data {csvFilePath}")
    df = pd.read_csv(csvFilePath, encoding='utf-8-sig')
    return df


# 데이터 구조 확인
"""
불러온 DataFrame의 기본 구조를 파악합니다.
구현 요건:
전체 행 수와 열 수를 출력합니다
각 컬럼의 이름과 자료형을 출력합니다
상위 5행을 출력해 실제 데이터 형태를 확인합니다
각 출력 결과가 무엇을 의미하는지 구분선과 제목으로 가독성 있게 표시합니다
"""
def explore_structure(dataFrame: pd.DataFrame):
    print('============ explore_structure')
    print(f"shape:\t{dataFrame.shape}")
    print(f"dtype:\t{dataFrame.dtypes}")
    print(f"head:\n{dataFrame.head(5)}")
    print("info:\n")
    dataFrame.info()
    # print(f"column_names:\n{dataFrame.columns}")
    # for col in dataFrame.columns:
    #     print(f"{col}:\t{dataFrame[col].mean}")
    # print(f"-----> {dataFrame['grade_year'].mean()}")



# 기술통계 출력
"""
수치형 컬럼의 기술통계를 출력해 데이터의 전반적인 분포를 파악합니다.
구현 요건:
df.describe()로 수치형 컬럼 전체의 기술통계를 출력합니다
각 통계 지표(count, mean, std, min, 25%, 50%, 75%, max)가 무엇을 의미하는지 설명하는 주석을 코드에 포함합니다
수치형 컬럼 각각의 평균을 반복문으로 순회하며 한 줄씩 출력합니다
"""
def show_statistics(dataFrame: pd.DataFrame):
    print('============ show_statistics')
    describe = dataFrame.describe()
    print(describe)
    numberDataFrame = dataFrame.select_dtypes(include=np.number)
    print(numberDataFrame)
    cols: list[str] = list(numberDataFrame.columns)
    print(f"cols: {cols}")
    for col in cols:
        print(f"{col.ljust(20)}👉\t mean: {round(numberDataFrame[col].mean(), 2)}, std: {round(numberDataFrame[col].std(), 2)}, min: {round(numberDataFrame[col].min(), 2)}, max: {round(numberDataFrame[col].max(), 2)}, 25%: {round(numberDataFrame[col].quantile(0.25), 2)}, 50%: {round(numberDataFrame[col].quantile(0.5), 2)}, 75%: {round(numberDataFrame[col].quantile(0.75), 2)}")


# 결측치 현황 파악
"""
각 컬럼에 결측치가 몇 개, 몇 %나 있는지 파악합니다.
구현 요건:
컬럼별 결측치 수와 비율(%)을 계산합니다
결측치가 1개 이상인 컬럼만 출력합니다
결측치 비율을 기준으로 심각도를 구분해 출력합니다 (낮음 / 주의 / 높음)
결과를 딕셔너리로 반환합니다.

심각도 기준:
5% 미만 낮음
5% 이상 ~ 20% 미만 주의
20% 이상 높음

확인 방법: sleep_hours, phone_hours, exercise_hours 3개 컬럼에서 결측치가 탐지되고 비율과 심각도가 함께 출력되면 완료입니다.
"""
def check_missing(dataFrame: pd.DataFrame):
    print('============ check_missing')
    missing_count = dataFrame.isnull().sum()
    missing_percent = (dataFrame.isnull().sum() / len(dataFrame)) * 100
    # 결측치 비율을 기준으로 심각도를 구분해 출력합니다 (낮음 / 주의 / 높음)
    severity_result = missing_percent.apply(lambda x: '낮음' if x < 5 else ('주의' if x < 20 else '높음'))
    tot = pd.DataFrame({'missing_count': missing_count, 'missing_percent': missing_percent, 'severity': severity_result})
    to_dict = tot.to_dict('index')
    print(f"{to_dict}")
    return to_dict






# NumPy로 직접 통계량 계산
"""
pandas의 describe()와 별도로, NumPy 함수를 직접 사용해 통계량을 계산하고 결과를 비교합니다.
이 기능을 구현하는 이유:
pandas는 내부적으로 NumPy 위에서 동작합니다. NumPy로 직접 계산해보면 "통계량이 어떻게 만들어지는지"를 체감할 수 있고, 이후 과제에서 행렬 연산·배열 필터링 등 NumPy를 적극 활용하게 됩니다.
구현 요건:
지정한 컬럼의 값을 NumPy 배열로 변환합니다 (.values 사용)
결측치가 포함된 경우 제거 후 계산합니다 (.dropna() 사용)
아래 5가지 통계량을 NumPy 함수로 각각 계산합니다: 평균, 표준편차, 중앙값, 최솟값, 최댓값
조건 필터링으로 "6시간 이상 공부하는 학생 수"를 계산합니다
pandas describe() 결과와 비교해 일치하는지 확인하는 출력을 포함합니다
"""
def numpy_stats(dataFrame: pd.DataFrame):
    print('============ numpy_stats')
    dataFrame = dataFrame.select_dtypes(include=np.number)
    cols: list[str] = list(dataFrame.columns)
    for col in cols:
        num_array = dataFrame[col].dropna().values
        print(f"{col.ljust(20)}👉\t mean: {round(np.mean(num_array),2)}\t std: {round(np.std(num_array),2)}\t median: {round(np.median(num_array),2)}\t min: {round(np.min(num_array),2)}\t max: {round(np.max(num_array),2)}")
    print(dataFrame.describe())





# main
def main():
    arguments = sys.argv[1:]
    if len(arguments) > 0:
        csvFilePath = arguments[0]
    else:
        csvFilePath = "data/student_habits.csv"  # 인자가 없을 때 사용할 기본값 경로

    dataFrame = load_data(csvFilePath)
    explore_structure(dataFrame)
    show_statistics(dataFrame)
    missing = check_missing(dataFrame)
    numpy_stats(dataFrame)


if __name__ == '__main__':
    main()