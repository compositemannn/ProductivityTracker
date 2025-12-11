from task import Task
from Timer import Timer

class ProductivitySession:

    def __init__(self):
        self.tasks = []
        self.actual_task = None
    def add_task(self, task_title):
        task = Task(task_title)

        if task in self.tasks:
            raise ValueError('Задача уже имеется в списке задач')
        
        self.tasks.append(task)
        print(f'Задача {task.title_actual_task} добавлена в список задач')
    
    def start_task(self, task_title):
        if self.active_task:
            print(f"⚠ Нельзя начать '{task_title}', пока '{self.active_task.title_actual_task}' выполняется!")
            return
        task = self._find_task(task_title)
        if not task:
            return  # Задача не найдена, выходим
        print(f'Старт задачи {task_title}')
        task.start()            # запускаем таймер задачи
        self.active_task = task # отмечаем задачу как активную
    
    def stop_task(self, task_title):
        task = self._find_task(task_title)
        if not task:
            return  # Задача не найдена, выходим
        print(f'Остановка задачи {task_title}')
        task.stop()
    
    def reset_task(self, task_title):
        task = self._find_task(task_title)
        if not task:
            return  # Задача не найдена, выходим
        print(f'Сброс задачи {task_title}')
        task.reset()
    
    def resume_task(self, task_title):
        task = self._find_task(task_title)
        if not task:
            return  # Задача не найдена, выходим
        print(f'Продолжение задачи {task_title}')
        task.resume()
    
    def show_stats(self):
        print('\n Текущая статистика')

        for task in self.tasks:
            print(task)
        print(f'Количество завершенных сессий - {task.timer.quality_cycles}')
    
    def _find_task(self, task_or_title):
        if isinstance(task_or_title, Task):
            title = task_or_title.title_actual_task
        elif isinstance(task_or_title, str):
            title = task_or_title
        else:
            raise TypeError("Ожидается строка или Task")

        for task in self.tasks:
            if task.title_actual_task == title:
                return task

        print(f"⚠️ Задача '{title}' не найдена.")
        return None
    


    
            
    

    
