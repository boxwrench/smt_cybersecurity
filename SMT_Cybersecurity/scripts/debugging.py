from pathlib import Path

import pandas as pd

def label_attacks_by_time(swat_file, attack_file, output_file):
    # 1. 데이터 불러오기
    swat_df = pd.read_csv(swat_file)
    attack_df = pd.read_csv(attack_file)

    # 2. 열 이름 정리 (공백, BOM 제거)
    swat_df.columns = swat_df.columns.str.strip()
    attack_df.columns = attack_df.columns.str.strip().str.replace('\ufeff', '', regex=True)

    # 3. datetime 변환
    swat_df['Timestamp'] = pd.to_datetime(swat_df['Timestamp'], format='%m/%d/%Y %I:%M:%S %p', errors='coerce')
    attack_df['Start Time'] = pd.to_datetime(attack_df['Start Time'], format='%m/%d/%Y %I:%M:%S %p', errors='coerce')
    attack_df['End Time'] = pd.to_datetime(attack_df['End Time'], format='%m/%d/%Y %I:%M:%S %p', errors='coerce')

    # 4. 디버깅: NaT 확인
    print("⏱️ NaT 개수 확인:")
    print("- SWaT NaT:", swat_df['Timestamp'].isna().sum())
    print("- Attack Start NaT:", attack_df['Start Time'].isna().sum())
    print("- Attack End NaT:", attack_df['End Time'].isna().sum())

    # 5. 라벨링
    columns_to_add = ['Attack #', 'Attack Point', 'Start State', 'Attack', 'Actual Change',
                      'Expected Impact or attacker intent', 'Unexpected Outcome']
    labels = []
    matched_count = 0

    for i, ts in enumerate(swat_df['Timestamp']):
        matched = attack_df[
            (attack_df['Start Time'].notna()) &
            (attack_df['End Time'].notna()) &
            (ts >= attack_df['Start Time']) & (ts <= attack_df['End Time'])
        ]

        if not matched.empty:
            matched_count += 1
            row = matched.iloc[0]
            labels.append({col: row[col] for col in columns_to_add})

            # 디버깅 출력 (처음 3개만)
            if matched_count <= 3:
                print(f"\n✅ 매칭 예시 {matched_count}: Timestamp = {ts}")
                print(matched[['Attack #', 'Start Time', 'End Time']])
        else:
            labels.append({col: None for col in columns_to_add})

    print(f"\n🎯 총 매칭된 공격 데이터: {matched_count}건")

    # 6. 병합 및 저장
    label_df = pd.DataFrame(labels)
    final_df = pd.concat([swat_df, label_df], axis=1)
    final_df.to_csv(output_file, index=False)
    print(f"📁 결과 저장 완료: {output_file}")


PROJECT_ROOT = Path(__file__).resolve().parents[1]
processed_dir = PROJECT_ROOT / "data" / "processed"

# ✅ 함수 실행
label_attacks_by_time(
    swat_file=processed_dir / "SWaT_Dataset_Attack_v0_fixed_timestamp.csv",
    attack_file=processed_dir / "List_of_attacks_Final_fixed.csv",
    output_file=processed_dir / "SWaT_Dataset_Labeled.csv",
)

