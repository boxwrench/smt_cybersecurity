from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
processed_dir = PROJECT_ROOT / "data" / "processed"
swat_file = processed_dir / "SWaT_Dataset_Attack_v0_fixed_timestamp.csv"
attack_file = processed_dir / "List_of_attacks_Final_fixed.csv"
output_file = processed_dir / "SWaT_Dataset_Labeled.csv"

# 데이터 불러오기
swat_df = pd.read_csv(swat_file)
attack_df = pd.read_csv(attack_file)

# 열 정리 및 시간 포맷 변환
swat_df.columns = swat_df.columns.str.strip()
attack_df.columns = attack_df.columns.str.strip().str.replace('\ufeff', '', regex=True)
swat_df['Timestamp'] = pd.to_datetime(swat_df['Timestamp'], format='%m/%d/%Y %I:%M:%S %p', errors='coerce')
attack_df['Start Time'] = pd.to_datetime(attack_df['Start Time'], format='%m/%d/%Y %I:%M:%S %p', errors='coerce')
attack_df['End Time'] = pd.to_datetime(attack_df['End Time'], format='%m/%d/%Y %I:%M:%S %p', errors='coerce')

# NaT 제거
swat_df = swat_df[swat_df['Timestamp'].notna()]
attack_df = attack_df.dropna(subset=['Start Time', 'End Time'])

# 복사할 열 목록
attack_columns = [
    'Attack #',
    'Start Time',
    'End Time',
    'Attack Point',
    'Start State',
    'Attack',
    'Actual Change',
    'Expected Impact or attacker intent',
    'Unexpected Outcome'
]

# 복사할 열들을 미리 None으로 채움
for col in attack_columns:
    swat_df[col] = None

# 매칭된 경우: SWaT 데이터에 공격 열 값 채워 넣기
for _, attack_row in attack_df.iterrows():
    mask = (swat_df['Timestamp'] >= attack_row['Start Time']) & (swat_df['Timestamp'] <= attack_row['End Time'])
    for col in attack_columns:
        swat_df.loc[mask, col] = attack_row[col]

# 라벨 컬럼 추가
swat_df['Label'] = swat_df['Attack #'].apply(lambda x: 'Attack' if pd.notna(x) else 'Normal')

# 저장
swat_df.to_csv(output_file, index=False)
print("✅ 모든 공격 열이 정확히 붙은 파일 저장됨:", output_file)
