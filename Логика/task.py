from Timer import Timer

class Task:
    
    def __init__(self, title):
        # если передали объект Task — скопировать его название
        if isinstance(title, Task):
            self._title = title._title
            self._completed_pomidoros = title._completed_pomidoros
            self.timer = Timer()
        # если строка — обычная инициализация
        elif isinstance(title, str):
            if not title.strip():
                raise ValueError("Название задачи не может быть пустым")
            self._title = title
            self._completed_pomidoros = 0
            self.timer = Timer()
        else:
            raise TypeError("Task ожидает строку или другой объект Task")

    def add_pomidoro(self):
        self._completed_pomidoros += 1
        
    @property
    def title_actual_task(self):
        return self._title
        
    @property
    def quality_pomidoros(self):
        return self._completed_pomidoros
    
    def start(self):
        print(f"Старт задачи '{self._title}'")
        self.timer.start_session()

    def stop(self):
        print(f"Остановка задачи '{self._title}'")
        self.timer.stop_timer()

    def resume(self):
        print(f"Продолжение задачи '{self._title}'")
        self.timer.resume_timer()

    def reset(self):
        print(f"Сброс задачи '{self._title}'")
        self.timer.reset_timer()
        
    def __str__(self):
        return f'Актуальная задача - {self._title}, количество сессий - {self._completed_pomidoros}'
        
    def __eq__(self, other): #позволяет сравнить два объекта, так как у объектов разные адреса памяти
        # other - другой класс, в котором есть название задачи
        if not isinstance(other, Task):
            return False
        return self._title == other._title


        
