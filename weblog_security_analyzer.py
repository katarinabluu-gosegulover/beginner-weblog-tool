import re
import pandas as pd
import os

# ----------------- 1. 설정 및 Regex 패턴 정의 -----------------
LOG_FILE_NAME = 'C:/Users/jinse/Downloads/weblog.txt' 
TOP_K = 5 # 출력할 상위 항목 개수

# Combined Log Format 기반으로 당신의 형식에 맞춘 Regex 패턴
LOG_PATTERN = re.compile(
    r'(?P<ip>\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})\s+'
    r'(?P<identifier>-)\s+'
    r'(?P<authuser>-)\s+'
    r'\[(?P<time>.*?)\]\s+'  # 4. 시간
    r'"(?P<request>.*?)"\s+' # 5. 요청
    r'(?P<status>\d{3})\s+'  # 6. 응답 상태
    r'(?P<bytes>\d+|-)\s+' # 7. 바이트 수
    r'(?P<referer>"-"|".*?"|-)\s+' # 8. Referer
    r'(?P<useragent>".*?")\s*$'  # 9. User Agent
)

def parse_log_file(file_path):
    """로그 파일을 파싱하고, 결과를 딕셔너리 리스트로 반환합니다."""
    parsed_data_list = []
    
    try:
        # errors='ignore'를 사용하여 파싱 불가능한 문자가 있을 경우 건너뜁니다.
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line_num, line in enumerate(f):
                line = line.strip()
                if not line:
                    continue

                match = LOG_PATTERN.match(line)
                if match:
                    parsed_data_list.append(match.groupdict())
                else:
                    print(f"경고: {line_num+1}번째 줄 파싱 실패: {line[:50]}...")
    except FileNotFoundError:
        print(f"오류: 로그 파일 '{file_path}'을 찾을 수 없습니다. 경로를 확인해주세요.")
        return None
    
    return parsed_data_list

# ----------------- 2. 메인 로직 실행 -----------------

if __name__ == "__main__":
    
    if not os.path.exists(LOG_FILE_NAME):
        print(f" 오류: 로그 파일 '{LOG_FILE_NAME}'을 찾을 수 없습니다.")
        exit()

    print("=== 로그 파일 파싱 시작 ===")
    data_list = parse_log_file(LOG_FILE_NAME)
    
    if not data_list:
        print("분석할 로그 데이터가 없습니다.")
        exit()

    print(f"총 {len(data_list)}개의 로그 라인 파싱 성공.")
    
    # DataFrame 변환
    df = pd.DataFrame(data_list)
    
    # ----------------- 3. 데이터 전처리 및 변환 -----------------
    
    # 3.1. 요청 경로, 상태 코드, 바이트 수 전처리
    df['url_path'] = df['request'].str.split(' ').str[1]
    df['status'] = df['status'].astype(str)
    df['bytes'] = pd.to_numeric(df['bytes'], errors='coerce').fillna(0).astype(int)
    
    # 3.2. 시간 필드 변환 (Brute-Force 분석을 위한 필수 단계)
    df['time'] = pd.to_datetime(df['time'], format='%d/%b/%Y:%H:%M:%S %z', errors='coerce')
    
    # 3.3. User Agent 브라우저 이름 추출
    df['browser'] = df['useragent'].str.extract(r'(\w+)/[\d.]+', expand=False).fillna('Unknown')
    
    print("=== 데이터 전처리 및 분석 컬럼 생성 완료. ===")

    # ----------------- 4. 핵심 분석 결과 출력 (Top-K) -----------------
    
    print("\n--- 핵심 분석 결과 출력 (Top-K) ---")
    print(f"\n[최다 접속 IP TOP-{TOP_K}]")
    print(df['ip'].value_counts().head(TOP_K).to_string())
    
    print(f"\n[최다 요청 URL TOP-{TOP_K}]")
    print(df['url_path'].value_counts().head(TOP_K).to_string())
    
    print(f"\n[최다 접속 브라우저 TOP-{TOP_K}]")
    print(df['browser'].value_counts().head(TOP_K).to_string())
    
    # ----------------- 5. 고급 보안 분석 -----------------
    
    # 5.1. 에러 로그 추출 (4XX/5XX)
    error_condition = df['status'].str.startswith('4') | df['status'].str.startswith('5')
    error_df = df[error_condition].copy() 

    print("\n=== 에러 로그 및 통계 ===")
    print(f" 총 {len(error_df)}개의 4XX/5XX 에러 로그가 발견되었습니다.")
    
    if len(error_df) > 0:
        print("\n[에러 코드 분포]")
        print(error_df['status'].value_counts().to_string())

    # 5.2. A07: Brute-Force 공격 탐지 (시간 기반 분석 및 최적화)
    
    AUTH_PATTERN = r'login|auth|signin|wp-login|user_login'
    # 1. 인증 경로 필터링
    auth_condition = df['url_path'].str.contains(AUTH_PATTERN, na=False, flags=re.IGNORECASE)

    # 2. 실패 상태 코드 필터링 (Brute-Force는 보통 실패를 반복)
    failure_condition = df['status'].str.startswith('4') | df['status'].str.startswith('5')

    # 3. 인증 경로에 접근했고 실패한 로그만 추출하여 분석 대상 최소화!
    auth_attempts_df = df[auth_condition & failure_condition].copy() 

    print("\n=== Brute-Force 공격 탐지 ===")

    if not auth_attempts_df.empty:
        
        # 4. 그룹 및 계산: IP별 요청 빈도 계산 (최적화된 대상에 대해서만 실행)
        request_rates = auth_attempts_df.groupby('ip').resample('60s', on='time', include_groups=False).size()
        request_rates.name = 'Request_Count'
        
        THRESHOLD = 10 # 1분당 최대 허용 요청 횟수
        brute_force_ips = request_rates[request_rates > THRESHOLD].index.get_level_values('ip').unique()
        
        if not brute_force_ips.empty:
            print(f"경고: 총 {len(brute_force_ips)}개의 IP가 Brute-Force 공격으로 의심됩니다. (1분당 {THRESHOLD}회 초과, 실패 로그 기반)")
            
            # 탐지된 IP에 해당하는 모든 로그 추출
            brute_force_logs = df[df['ip'].isin(brute_force_ips)]
            
            print("\n[Brute-Force 의심 IP 목록 및 총 시도 횟수]")
            print(brute_force_logs['ip'].value_counts().head(TOP_K).to_string())
            print("\n[Brute-Force 의심 로그 예시 (최신순 5개)]")
            print(brute_force_logs[['ip', 'time', 'url_path', 'status']].sort_values(by='time', ascending=False).head(5).to_string())
            
        else:
            print("Brute-Force 공격(인증 경로 대량 접근)은 탐지되지 않았습니다.")
    else:
        print("분석 대상(인증 경로 접근 & 실패 로그)이 없어 Brute-Force 탐지 분석을 건너뜁니다.")


    # 5.3. 패턴 기반 통합 보안 분석 (SQLi, XSS, LFI, OWASP 추가)
    
    SQLI_PATTERN = r'SELECT|UNION|DROP|EXEC|OR\s+1\s*=\s*1|SLEEP\(|xp_cmdshell'
    XSS_PATTERN  = r'<script|onerror=|onload=|javascript:|eval\(|\%3Cscript'
    LFI_PATTERN  = r'\.\.\/|\.\.\\|\%2e\%2e\/|\/etc\/passwd|c\:\\windows'
    # A02/A04/A08 관련 패턴 추가 (민감 정보, 관리 파일 접근 시도)
    OWASP_ADDED_PATTERN = r'password|admin|backup|secret|ssh|wget|curl|\.git|\.env|\.log|\.sql'

    COMBINED_SECURITY_PATTERN = re.compile(
        SQLI_PATTERN + r'|' + XSS_PATTERN + r'|' + LFI_PATTERN + r'|' + OWASP_ADDED_PATTERN,
        re.IGNORECASE
    )

    security_condition = df['request'].str.contains(COMBINED_SECURITY_PATTERN, na=False)
    malicious_df = df[security_condition].copy()

    print("\n=== 패턴 기반 통합 보안 분석 ===")

    if len(malicious_df) > 0:
        print(f"심각 경고: 총 {len(malicious_df)}개의 SQLi, XSS, LFI 등 의심 요청이 탐지되었습니다.")
        
        # 5.4. 악의적 요청 상세 분류 및 출력
        malicious_df['Attack_Type'] = 'OWASP_Other' # 기본값: 위 3가지에 해당되지 않는 추가 OWASP 패턴
        
        # SQLi, XSS, LFI 패턴으로 분류 (중복 매칭 시 앞선 패턴 우선)
        sqli_match = malicious_df['request'].str.contains(SQLI_PATTERN, na=False, flags=re.IGNORECASE)
        malicious_df.loc[sqli_match, 'Attack_Type'] = 'SQLi'
        
        xss_match = malicious_df['request'].str.contains(XSS_PATTERN, na=False, flags=re.IGNORECASE)
        malicious_df.loc[xss_match & (malicious_df['Attack_Type'] != 'SQLi'), 'Attack_Type'] = 'XSS'
        
        lfi_match = malicious_df['request'].str.contains(LFI_PATTERN, na=False, flags=re.IGNORECASE)
        # 이미 SQLi/XSS로 분류된 것을 제외하고 LFI로 분류
        malicious_df.loc[lfi_match & (malicious_df['Attack_Type'] != 'SQLi') & (malicious_df['Attack_Type'] != 'XSS'), 'Attack_Type'] = 'LFI'
        
        print("\n[공격 유형별 탐지 요청 수]")
        print(malicious_df['Attack_Type'].value_counts().to_string())

        print("\n[상세 악의적 요청 로그 예시 (공격 유형별 정렬)]")
        final_output = malicious_df[['Attack_Type', 'ip', 'time', 'url_path', 'request']].sort_values(by='Attack_Type')
        print(final_output.head(100).to_string())
        
    else:
        print("패턴 기반 악의적 요청은 탐지되지 않았습니다.")