import yfinance as yf
import matplotlib.pyplot as plt
import datetime
import time
import pytz
import schedule

# -----------------------------
# 설정
# -----------------------------

ticker_symbol = "NVDA"
tz_korea = pytz.timezone("Asia/Seoul")

# 미국 주식장 시간 기준
# 한국 23:30 == 미국 09:30 EDT(서머타임 적용 시)
start_kr = datetime.time(23, 30)
end_us_market = datetime.time(6, 0)  # 한국시간

# -----------------------------
# 함수: 주가 데이터 수집 + 그래프 저장
# -----------------------------

def fetch_and_plot():
    now = datetime.datetime.now(tz_korea)
    print(f"[{now.strftime('%Y-%m-%d %H:%M:%S')}] NVDA 주가 수집 중...")

    # 1시간 전 시점 ~ 현재까지 데이터 1분봉
    start = now - datetime.timedelta(hours=1)
    stock = yf.download(ticker_symbol,
                        start=start,
                        end=now,
                        interval="1m",
                        progress=False)

    if stock.empty:
        print("데이터 수신 실패 또는 거래 시간 아님")
        return

    plt.figure(figsize=(8, 5))
    plt.plot(stock.index, stock["Close"], label="Close Price")
    plt.title(f"{ticker_symbol} Price {now.strftime('%Y-%m-%d %H:%M')}")
    plt.xlabel("Time")
    plt.ylabel("Price (USD)")
    plt.grid()
    plt.legend()

    filename = f"{ticker_symbol}_{now.strftime('%Y%m%d_%H%M')}.png"
    plt.savefig(filename)
    plt.close()
    print(f"📊 저장됨: {filename}")

# -----------------------------
# 스케줄 설정
# -----------------------------

def job_scheduler():
    now = datetime.datetime.now(tz_korea).time()
    # 23:30 이후 ~ 06:00 까지
    if now >= start_kr or now < end_us_market:
        fetch_and_plot()

# 매일 23:30 이후부터 1시간마다 실행
schedule.every().day.at("23:30").do(job_scheduler)
schedule.every().day.at("00:30").do(job_scheduler)
schedule.every().day.at("01:30").do(job_scheduler)
schedule.every().day.at("02:30").do(job_scheduler)
schedule.every().day.at("03:30").do(job_scheduler)
schedule.every().day.at("04:30").do(job_scheduler)
schedule.every().day.at("05:30").do(job_scheduler)
schedule.every().day.at("06:00").do(job_scheduler)

# -----------------------------
# 메인 루프
# -----------------------------

print("자동 주가 수집 스크립트 시작...")
while True:
    schedule.run_pending()
    time.sleep(30)
