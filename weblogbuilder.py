import random
import faker

class weblogbuilder:
    def __init__(self):
        self.mod = 'apache'
        self.ips = []
        self.identifiers = []
        self.users = []
        self.dates = []
        self.methods = []
        self.urls = []
        self.state_codes = []
        self.referers = []
        self.bytes_sizes = []
        self.user_agents = []
        
        self.faker = faker.Faker()
        
    '''
    build weblog
    
    mode:
        0: build log entirely random
        1: build log like real world
    '''    
    def build(self, mode:int = 0, size:int = 100_000):
        if mode == 0:
            return
        elif mode ==1:
            pass
        else:
            pass
    
    ''' 
    build self.ips randomly
    
    size: number of ips
    '''
    def build_ip(self, size:int = 5):
        if (size <= 0 or size > 255): #임시 magic number
            raise Exception('size must be greater than 0')
        else:
            while len(self.ips) < size:
                self.ips.append(self.faker.ipv4())
                self.ips = list(set(self.ips))  # 성능 저하 우려
        return
    
    def build_identifier(self):
        pass
    
    def build_users(self):
        pass
    
    def build_dates(self):
        pass
    
    '''
    mode:
        0: build methods random
        1: build methods for user input(args)
    size: number of methods
    '''
    def build_methods(self, mode:int = 0, size:int = None, *args):
        if mode == 0:
            for method in args:
                self.methods.append(method)
        else:
            if size <= 0:
                raise Exception('size must be greater than 0')
            
            while len(self.methods) < size:
                self.methods.append(self.faker.http_method())
                self.methods = list(set(self.methods))
            
    ''' 
    build self.urls randomly
    
    mode:
        0: build urls random
        1: build urls for user input(args)
    size: number of urls
    '''
    def build_urls(self, mode:int = 0, size:int = None, *args):
        if (mode == 0):
            if size <= 0:
                raise Exception('size must be greater than 0')
        
            while len(self.urls) < size:
                self.urls.append(self.faker.url())
                self.urls = list(set(self.urls))
        else:
            for url in args:
                self.urls.append(url)
                
                
    def build_state_codes(self):
        pass
    def build_bytes_sizes(self):
        pass
    def build_user_agents(self):
        pass
    
weblogbuilder()