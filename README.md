
# 비기너 커리큘럼 weblog-tool 과제

## welog-tool
access_log 파일의 로그를 분석하는 파이썬 툴 제작

CLI, GUI 양식 상관 하지 않으나, python으로 제작 필요

weblog 양식

`(ip) (식별자) (인증 사용자명) (시간) (요청 첫번째 행 값) (응답 상태) (바이트 수) (Referer) (User Agent)`

*식별자, 인증 사용자명, Referer은 해당 과제에서 -로 대체됨*

**Extend Web log 양식을 따르며, 아래 링크에서 자세한 내용을 볼 수 있습니다.**
[https://httpd.apache.org/docs/2.4/ko/logs.html](https://httpd.apache.org/docs/2.4/ko/logs.html)

```[plaintext]
필요 기능:
    weblog 양식에서의 각 요소(ip, 응답 상태 등)의 종류 및 수 집게, top-k 분류
    에러 로그 추출(4XX,5XX)
    ??? 공격 여부 파악 및 관련 로그 출력

예시: top-2 (IP, status, User-Agent)
    [IP]
    123.23.45.3 100
    94.23.12.11 97

    [status]
    200: 70001
    404: 1234

    [User-Agent]
    Chrome 48842
    Safari 12312

고급 기능:
    악의적 요청으로 판단되는 모든 로그 분류 및 출력
```
## 업로드 양식

파일, 폴더 이름 등 자유

requirements.txt에 requiremnets 작성
(파이썬 가상환경 적용 필수)
`python3 -m venv .venv
`pip freeze > requirements.txt`

## 업로드 방식
### 1. fork
   
브라우저로 이동

[https://github.com/SII-git/beginner-weblog-tool](https://github.com/SII-git/begginer-weblog-tool)

우측 상단 Fork 버튼 클릭

내 계정에 저장소 복사됨
  
예: `https://github.com/[자기 ID]/beginner-weblog-tool/`

### 2. 로컬 과제 폴더에 Git 초기화
```bash
cd [과제 폴더]
git init
```
### 3. 원격 저장소 연결
```bash
# origin: 내가 Fork한 저장소
git remote add origin https://github.com/[자기 ID]/beginner-weblog-tool.git
```
### 4. 자기 이름 브랜치 생성
```bash
git checkout -b [자기 ID]
```
예: `git checkout -b hong1234`

### 5. 과제 자료 다운로드
```bash
git pull origin main
```

### 6. 과제 파일 업로드 및 커밋
```bash
git add .
git commit -m "[커밋 메시지]"
```
### 7. fork한 저장소에 push
```bash
git push origin [자기 ID]
```

예: `git push origin hong1234`

### 8. github 에서 pull request 생성 
브라우저에서 \[자기 ID\]/beginner-weblog-tool 저장소로 이동

"Compare & pull request" 버튼 클릭

다음 조건으로 PR 생성:
- base repository: SII-git/begginer-weblog-tool
- base branch: \[자기 ID\]
- compare: \[자기 ID\]:\[자기 ID\]

## 다른 사람꺼 확인
다른 사람 브랜치 확인
```bash
git clone https://github.com/SII-git/begginer-weblog-tool.git
git checkout [다른 사람 ID]
```
다른 사람 태그 확인
```bash
git clone https://github.com/SII-git/begginer-weblog-tool/.git
git checkout tags/[다른 사람 ID]-[version]
```
