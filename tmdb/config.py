'''
Reads pipeline.cfg using Python's configparser, 
and exposes those settings as simple attributes 
(config.base_url, config.language, config.max_pages).
Makes sure max_pages comes back as a real integer, not text.
'''

import configparser


class ConfigManager:
    def __init__(self, config_path='pipeline.cfg'):
        self.config = configparser.ConfigParser()  #Create a ConfigParser object
        self.config.read(config_path)   # read a file
        self.base_url = self.config['TMDB']['base_url']
        self.language = self.config['TMDB']['language']
        self.max_pages = self.config.getint('TMDB', 'max_pages')
        
        

if __name__=='__main__':
    tdbcp = ConfigManager()
    print(tdbcp.base_url)
    print(tdbcp.language)
    print(tdbcp.max_pages)
    print(type(tdbcp.max_pages))
    