from urllib.request import urlopen
from find_links import LinkFinder
from web_info import *
from file_works import *


class Crawl:

    project_name = ''
    base_url = ''
    domain_name = ''
    queue_file = ''
    crawled_file = ''
    queue = set()
    crawled = set()

    def __init__(self, project_name, base_url, domain_name):
        Crawl.project_name = project_name
        Crawl.base_url = base_url
        Crawl.domain_name = domain_name
        Crawl.queue_file = Crawl.project_name + '/link_queue.txt'
        Crawl.crawled_file = Crawl.project_name + '/crawled_links.txt'
        self.boot()
        self.crawl_page('First spider', Crawl.base_url)

    # Creates directory and files for project on first run and starts the spider
    @staticmethod
    def boot():
        create_project_dir(Crawl.project_name)
        create_data_files(Crawl.project_name, Crawl.base_url)
        Crawl.queue = file_to_set(Crawl.queue_file)
        Crawl.crawled = file_to_set(Crawl.crawled_file)

    # Updates user display, fills queue and updates files
    @staticmethod
    def crawl_page(thread_name, page_url):
        if page_url not in Crawl.crawled:
            print(thread_name + ' now crawling ' + page_url)
            print('Queue ' + str(len(Crawl.queue)) + ' | Crawled  ' + str(len(Crawl.crawled)))
            Crawl.add_links_to_queue(Crawl.gather_links(page_url))
            Crawl.queue.remove(page_url)
            Crawl.crawled.add(page_url)
            Crawl.update_files()

    # Converts raw response data into readable information and checks for proper html formatting
    @staticmethod
    def gather_links(page_url):
        html_string = ''
        try:
            response = urlopen(page_url)
            if 'text/html' in response.getheader('Content-Type'):
                html_bytes = response.read()
                html_string = html_bytes.decode("utf-8")
            finder = LinkFinder(Crawl.base_url, page_url)
            finder.feed(html_string)
        except Exception as e:
            print(str(e))
            return set()
        return finder.page_links()

    # Saves queue data to project files
    @staticmethod
    def add_links_to_queue(links):
        for url in links:
            if (url in Crawl.queue) or (url in Crawl.crawled):
                continue
            if Crawl.domain_name != get_domain_name(url):
                continue
            Crawl.queue.add(url)

    @staticmethod
    def update_files():
        set_to_file(Crawl.queue, Crawl.queue_file)
        set_to_file(Crawl.crawled, Crawl.crawled_file)
