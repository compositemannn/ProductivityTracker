import time
import threading
import sys


class Timer:

    WORK_TIME = 30 * 60
    SHORT_BREAK = 5 * 60
    LONG_BREAK = 15 * 60

    def __init__(self):
        self._mode = 'Work'
        self._completed_cycles = 0
        self._is_running = False
        self._is_stopped = False #маркер помогает понять, что таймер остановлен или нет
        self._thread = None 
        self.pause_time = None
        self.start_time = None
        self.remaining_time = self.WORK_TIME

    @property
    def actual_mode(self):
        return self._mode
    
    @property
    def quality_cycles(self):
        return f'{self._completed_cycles} - количество завершенных циклов'
    
    def complete_cycles(self):
        self._is_running = False
        if self._mode == 'Work':
            self._completed_cycles += 1
            if self._completed_cycles % 4 == 0:
                self._mode = 'Long_Break'
            else:
                self._mode = 'Short_Break'
        else:
            self._mode = 'Work'
    
    def _run_timer(self):
        self.start_time = time.time()
        print(f"Start {self._mode} session")
        last_len = 0

        while self._is_running and self.remaining_time > 0:
            elapsed = time.time() - self.start_time #примерно секунда
            self.remaining_time = self.remaining_time - elapsed
            if self.remaining_time < 0: #чтобы вывод не был отрицательным
                self.remaining_time = 0
            minutes = int(self.remaining_time // 60)
            seconds = int(self.remaining_time % 60)
            self.start_time = time.time()
            s = f"Осталось {minutes:02d}:{seconds:02d}"
            sys.stdout.write('\r' + s.ljust(last_len))
            sys.stdout.flush()
            last_len = len(s)
            time.sleep(1)

        if self._is_running: #цикл завершен и переменная True -> условие пройдет, если нажали stop_timer, то цикл не завершится и переменная станет False и условие не пройдет
            self.complete_cycles()
            print()
            print(f'{self._completed_cycles} - количество завершенных циклов')
            self._is_running = False

    
    def start_session(self):
        if self._is_running == True:
            raise RuntimeError('Таймер уже запущен!')
        if self._thread and self._thread.is_alive():
            print("⌛ Ожидание завершения предыдущего потока...")
            self._thread.join()  # ждём завершения старого потока
        self._is_running = True
        self._is_stopped = False
        if self._mode == 'Work':
            self.remaining_time = self.WORK_TIME
        elif self._mode == 'Long_Break':
            self.remaining_time = self.LONG_BREAK
        else:
            self.remaining_time = self.SHORT_BREAK
        self._thread = threading.Thread(target=self._run_timer) #создание второстепенного потока для подсчета времени сессии
        self._thread.start()

    def reset_timer(self):
        if self._is_running == False and self._is_stopped == False:
            raise RuntimeError('Таймер не запущен!')
        print("\nСброс таймера...")
        self._is_running = False
        self._is_stopped = False
        self.remaining_time = 0
        if self._thread: #завершение потока второстепенного
            self._thread.join()
    
    def stop_timer(self):
        if self._is_running == False:
            raise RuntimeError('Таймер не запущен!')
        print("\nОстановка таймера...")
        self._is_running = False
        self._is_stopped = True
        if self._thread: #завершение потока второстепенного
            self._thread.join()
    
    def resume_timer(self):
        if self._is_running:
            print("⚠ Таймер уже идёт.")
            return
        if self.remaining_time <= 0:
            print("⚠ Нет времени для продолжения.")
            return
        print("▶ Продолжение работы...")
        self._is_running = True
        self._is_stopped = False
        self._thread = threading.Thread(target=self._run_timer)
        self._thread.start()

# pom_timer = Timer()
# print(pom_timer.actual_mode)
# pom_timer.start_session()
# time.sleep(5)
# pom_timer.stop_timer()
# pom_timer.reset_timer()


                
