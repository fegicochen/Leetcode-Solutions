import threading
class H2O:
    def __init__(self):
        self.h_sem = threading.Semaphore(2)
        self.o_sem = threading.Semaphore(0)
        self.h_count = 0


    def hydrogen(self, releaseHydrogen: 'Callable[[], None]') -> None:
        
        # releaseHydrogen() outputs "H". Do not change or remove this line.
        self.h_sem.acquire()
        releaseHydrogen()
        self.h_count += 1
        if self.h_count == 2:
            self.o_sem.release()

    def oxygen(self, releaseOxygen: 'Callable[[], None]') -> None:
        
        # releaseOxygen() outputs "O". Do not change or remove this line.
        self.o_sem.acquire()
        releaseOxygen()
        self.h_sem.release(2)
        self.h_count = 0