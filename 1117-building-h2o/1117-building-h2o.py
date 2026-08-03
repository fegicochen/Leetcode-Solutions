import threading
class H2O:
    def __init__(self):
        self.h_sem = threading.Semaphore(2)
        self.o_sem = threading.Semaphore(0)
        self.lock = threading.Lock()
        self.h_count = 0


    def hydrogen(self, releaseHydrogen: 'Callable[[], None]') -> None:
        self.h_sem.acquire()
        releaseHydrogen()

        with self.lock:
            self.h_count += 1
            if self.h_count == 2:
                self.h_count = 0
                self.o_sem.release()

    def oxygen(self, releaseOxygen: 'Callable[[], None]') -> None:
        self.o_sem.acquire()
        releaseOxygen()
        self.h_sem.release(2)