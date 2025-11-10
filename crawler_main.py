import threading
from queue import Queue
from crawl_web import Crawl
from web_info import *
from file_works import *

#Files will be created in the folder with this name.
PROJECT_NAME = 'link_crawler'
#Just provide the main domain link of a website
HOMEPAGE_LINK = 'https://www.semrush.com/'
#Seaparate the main domain name from TLD
DOMAIN_NAME = get_domain_name(HOMEPAGE_LINK)
#Create text file to keep the record of links and work with it.
QUEUE_FILE = PROJECT_NAME + '/link_queue.txt'
CRAWLED_FILE = PROJECT_NAME + '/crawled_links.txt'
#Define the number of threads that will work simultaneously
NUMBER_OF_THREADS = 6
queue = Queue()

Crawl(PROJECT_NAME, HOMEPAGE_LINK, DOMAIN_NAME)


# Create worker threads (will die when main exits)
def create_workers():
    for _ in range(NUMBER_OF_THREADS):
        t = threading.Thread(target=work)
        t.daemon = True
        t.start()


# Do the next job in the queue
def work():
    while True:
        url = queue.get()
        Crawl.crawl_page(threading.current_thread().name, url)
        queue.task_done()


# Each queued link is a new job
def create_jobs():
    for link in file_to_set(QUEUE_FILE):
        queue.put(link)
    queue.join()
    crawl()


# Check if there are items in the queue, if so crawl them
def crawl():
    queued_links = file_to_set(QUEUE_FILE)
    if len(queued_links) > 0:
        print(str(len(queued_links)) + ' links in the queue')
        create_jobs()


create_workers()
crawl()
