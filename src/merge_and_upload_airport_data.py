
import pandas as pd
from google.colab import userdata
import subprocess
import os


# ==========================================
# 1. 데이터 수집 설정
# ==========================================

airports = [
    "INC", "GMP", "CJJ", "YNY",
    "KUV", "WJU", "PUS", "CJU",
    "TAE", "KWJ", "RSU", "USN",
    "KPO", "HIN"
]

years = ["2025", "2026"]

months = [
    "01", "02", "03", "04",
    "05", "06", "07", "08",
    "09", "10", "11", "12"
]

base_url = (
    "https://raw.githubusercontent.com/"
    "Jseungjin/flight-delay-prediction/main/data/raw/"
)

urls = [
    f"{base_url}{airport}_{year}_{month}.xlsx"
    for airport in airports
    for year in years
    for month in months
]


# ==========================================
# 2. 데이터 수집
# ==========================================

dfs = []
failed_urls = []

for url in urls:
    try:
        df = pd.read_excel(url)
        dfs.append(df)

    except Exception as e:
        failed_urls.append(url)
        print(f"수집 실패: {url}")


if not dfs:
    raise RuntimeError("수집된 데이터가 없습니다.")

merged_df = pd.concat(dfs, ignore_index=True)


# ==========================================
# 3. 데이터 수집 및 병합 결과 확인
# ==========================================

print("수집 성공 파일 수:", len(dfs))
print("수집 실패 파일 수:", len(failed_urls))
print("병합 데이터 행 수:", len(merged_df))
print("병합 데이터 열 수:", len(merged_df.columns))

if failed_urls:
    print("\n실패한 URL 목록:")
    for url in failed_urls:
        print(url)


# ==========================================
# 4. GitHub 저장소 복제
# ==========================================

token = userdata.get("GH_TOKEN")

repo_url = (
    f"https://{token}@github.com/"
    "Jseungjin/flight-delay-prediction.git"
)

repo_path = "/content/flight-delay-prediction"

if not os.path.exists(repo_path):

    result = subprocess.run(
        ["git", "clone", repo_url, repo_path],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print(result.stderr.replace(token, "[TOKEN]"))
        raise RuntimeError("저장소 복제 실패")

    print("저장소 복제 성공!")

else:
    print("기존 저장소 폴더 사용")


# ==========================================
# 5. 통합 CSV 저장
# ==========================================

target_path = os.path.join(repo_path, "data", "processed")

os.makedirs(target_path, exist_ok=True)

csv_path = os.path.join(
    target_path,
    "merged_airport_data.csv"
)

merged_df.to_csv(
    csv_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nCSV 저장 완료!")
print(
    "파일 크기 (MB):",
    round(os.path.getsize(csv_path) / (1024 * 1024), 2)
)


# ==========================================
# 6. Git 명령 실행 함수
# ==========================================

def run_git(command):

    result = subprocess.run(
        command,
        cwd=repo_path,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print(result.stderr)
        raise RuntimeError("Git 명령 실행 실패")

    if result.stdout:
        print(result.stdout)

    return result


# ==========================================
# 7. Git 작성자 설정
# ==========================================

run_git(["git", "config", "user.name", "Jseungjin"])

run_git([
    "git", "config",
    "user.email",
    "128967357+Jseungjin@users.noreply.github.com"
])


# ==========================================
# 8. Git 파일 추가
# ==========================================

run_git([
    "git", "add",
    "data/processed/merged_airport_data.csv"
])


# ==========================================
# 9. 변경사항 확인 및 Commit
# ==========================================

status = run_git([
    "git", "status",
    "--porcelain"
])

if status.stdout.strip():

    run_git([
        "git", "commit",
        "-m", "Update merged airport dataset"
    ])

    print("Commit 완료!")

else:

    print("변경사항이 없습니다. Commit을 건너뜁니다.")


# ==========================================
# 10. GitHub Push
# ==========================================

run_git([
    "git", "push",
    "origin", "main"
])

print("\nGitHub 업로드 완료!")
print(
    "https://github.com/Jseungjin/flight-delay-prediction"
)
