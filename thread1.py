'''
demo threading 1
'''

from loguru import logger
import threading
import time
import queue

counter = 0

my_lock = threading.Lock()

my_queue = queue.Queue(1000)

def thread_info():
    return f"{threading.current_thread().name} [{threading.current_thread().native_id}]"

def job1(durasi=0.02):
    
#     my_lock.acquire()
    
    with my_lock:
        try:
            thread_info_data = thread_info()
            
            global counter
            logger.debug(f"Job start at {thread_info_data} ==> counter = {counter}")
            
            counter += 1
        except:
            pass
#     my_lock.release()
    
    time.sleep(durasi)
    logger.debug(f"Job finish at {thread_info_data} ==> counter = {counter}")
    
#     my_lock.release()
    


if __name__ == "__main__":
    logger.info("Demo threading")
    
    logger.info(f"Main program running at {thread_info()}")
    
#     sampel job sekuensial, no parallel
    tstart = -time.perf_counter_ns()
    
    # for i in range(10):
    #     job1()

#     thd1 = threading.Thread(name="Thread1",target=job1,args=(0.5,), daemon=True)
#     thd2 = threading.Thread(name="Thread2",target=job1,args=(0.5,), daemon=True)
#     thd3 = threading.Thread(name="Thread3",target=job1,args=(0.5,), daemon=True)
#     thd4 = threading.Thread(name="Thread4",target=job1,args=(0.5,), daemon=True)
#     thd5 = threading.Thread(name="Thread5",target=job1,args=(0.5,), daemon=True)
# #     
#     thd1.start()
#     thd2.start()
#     thd3.start()
#     thd4.start()
#     thd5.start()
# #     
#     thd1.join()
#     thd2.join()
#     thd3.join()
#     thd4.join()
#     thd5.join()
    
    lst_thd = []
    for i in range(1000):
        lst_thd.append( threading.Thread(name=f"Thread-{i+1}",target=job1,args=(0.1,), daemon=True) )
        
    for i, thread_obj in enumerate(lst_thd):
        thread_obj.start()
        
    for i, thread_obj in enumerate(lst_thd):
        thread_obj.join()
        
    
    tstart += time.perf_counter_ns()
    
    logger.info(f"Duration = {tstart/1e6} ms")
    
    while True:
        logger.info("Main program alive...")
        time.sleep(0.5)
    
    logger.info("Byeee")