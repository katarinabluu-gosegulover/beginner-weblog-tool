import re
from collections import Counter, defaultdict

class logger:
    def __init__(self, logs:dict = None):
        self.logs = logs

        self.log_pattern = re.compile(
            r'(?P<ip>\S+)\s'                 # IP
            r'(?P<identifer>\S+)\s'          # 식별자
            r'(?P<username>\S+)\s'           # 사용자명
            r'\[(?P<time>[^\]]+)\]\s'        # 요청 시간
            r'"(?P<method>\S+)\s'            # HTTP 메서드
            r'(?P<url>\S+)\s'                # 요청 URL
            r'(?P<protocol>[^"]+)"\s'        # HTTP 프로토콜
            r'(?P<status>\d{3})\s'           # HTTP 상태 코드
            r'(?P<size>\S+)\s'               # 응답 크기
            r'(?P<referer>".*?"|-)\s'        # Referer
            r'"(?P<useragent>[^"]*)"'        # User-Agent
        )
        
        self.stats = defaultdict(Counter)
        
        for line in logs:
            match = self.log_pattern.match(line)
            if match:
                data = match.groupdict()

                self.stats['ip'][data['ip']] += 1
                self.stats['method'][data['method']] += 1
                self.stats['url'][data['url']] += 1
                self.stats['protocol'][data['protocol']] += 1
                self.stats['status'][data['status']] += 1
                self.stats['useragent'][data['useragent']] += 1
    
    def print_statistcs(self, size:int = 5):
        print("=== 로그 통계 ===")
        for key, counter in self.stats.items():
            print(f"\n[{key.upper()}]")
            if size == -1:
                size = max(int)
            for value, count in counter.most_common(size):
                print(f"{value}: {count}")
        print()
    
    def print_ip_statistics(self, size:int = 5):
        print("=== IP 통계 ===")
        for key, counter in self.stats.items():
            if key == 'ip':
                if size == -1:
                    size = max(int)
                for value, count in counter.most_common(size):
                    print(f"{value}: {count}")
        print()
    
    def print_method_statistics(self, size:int = 5):
        print("=== Method 통계 ===")
        for key, counter in self.stats.items():
            if key == 'method':
                if size == -1:
                    size = max(int)
                for value, count in counter.most_common(size):
                    print(f"{value}: {count}")
        print()
        
    def print_protocol_statistics(self, size:int = 5):
        print("=== Protocol 통계 ===")
        for key, counter in self.stats.items():
            if key == 'protocol':
                if size == -1:
                    size = max(int)
                for value, count in counter.most_common(size):
                    print(f"{value}: {count}")
        print()
        
    def print_status_statistics(self, size:int = 5):
        print("=== Status 통계 ===")
        for key, counter in self.stats.items():
            if key == 'status':
                if size == -1:
                    size = max(int)
                for value, count in counter.most_common(size):
                    print(f"{value}: {count}")
        print()
        
    def print_useragent_statistics(self, size:int = 5):
        print("=== User-Agent 통계 ===")
        for key, counter in self.stats.items():
            if key == 'useragent':
                if size == -1:
                    size = max(int)
                for value, count in counter.most_common(size):
                    print(f"{value}: {count}")
        print()
        
logs = []
with open('access_logs') as f:
    logss = f.read()
    logs = logss.split('\n')


logg = logger(logs)
logg.print_statistcs(10)


logg.print_ip_statistics()
logg.print_method_statistics()
logg.print_protocol_statistics()
logg.print_status_statistics()
logg.print_useragent_statistics()