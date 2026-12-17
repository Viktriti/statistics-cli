\# statistics-cli



Калькулятор статистических показателей.



Итоговый проект по курсу «Программирование на Python».

Вариант №3.



\## Описание проекта



Консольная утилита для обработки и анализа числовых данных.

Программа загружает числа из текстового файла, фильтрует

выбросы, выполняет нормализацию и рассчитывает статистические

показатели.



\## Возможности



\- Загрузка числовых данных из файла.

\- Фильтрация выбросов по заданному порогу.

\- Фильтрация по диапазону значений.

\- Нормализация Min-Max и Z-score.

\- Расчёт среднего арифметического, медианы, дисперсии,

&#x20; стандартного отклонения, минимума, максимума и размаха.

\- Последовательная обработка данных через конвейер.

\- Логирование в консоль и файл.

\- Сохранение результатов в выходной файл.



\## Установка



Требуется Python 3.13.



Установка зависимостей:



```powershell

python -m pip install -r requirements.txt

```



\## Структура проекта



```text

statistics-cli/

├── README.md

├── REPORT.md

├── LICENSE

├── requirements.txt

├── .gitignore

├── main.py

├── data/

│   └── values.txt

├── src/

│   └── statscli/

│       ├── \_\_init\_\_.py

│       ├── factories/

│       │   ├── \_\_init\_\_.py

│       │   └── transformers.py

│       ├── decorators/

│       │   ├── \_\_init\_\_.py

│       │   └── tools.py

│       ├── analyzers/

│       │   ├── \_\_init\_\_.py

│       │   └── analyzer.py

│       ├── pipeline/

│       │   ├── \_\_init\_\_.py

│       │   └── processor.py

│       └── logger.py

├── tests/

│   ├── \_\_init\_\_.py

│   ├── test\_factories.py

│   ├── test\_decorators.py

│   ├── test\_analyzers.py

│   ├── test\_pipeline.py

│   └── test\_cli.py

└── examples/

&#x20;   └── demo\_usage.sh

```



\## Назначение модулей



| Модуль | Назначение |

|---|---|

| transformers.py | Фабрики-замыкания для преобразования данных |

| tools.py | Декораторы |

| analyzer.py | Класс Dataset и расчёт статистики |

| processor.py | Класс-конвейер Pipeline |

| logger.py | Настройка логирования |

| main.py | Интерфейс командной строки |

| tests/ | Автоматические тесты |



\## Формат входных данных



Входной файл имеет формат TXT.

Числа разделяются пробелами или переносами строк.

Дробная часть отделяется точкой.



Пример файла data/values.txt:



```text

12.5

15.3

14.8

100.0

13.9

14.2

15.1

13.5

```



Значение 100.0 используется для демонстрации

фильтрации выбросов.



\## Аргументы командной строки



| Аргумент | Назначение |

|---|---|

| -i, --input | Путь к входному файлу |

| -o, --output | Путь к выходному файлу |

| --mode | Режим работы программы |

| --min-value | Нижняя граница диапазона |

| --max-value | Верхняя граница диапазона |

| --outlier-threshold | Порог удаления выбросов |

| --normalize | Метод нормализации: minmax или zscore |

| -v, --verbose | Подробное логирование |

| -h, --help | Справка |



\## Режимы работы



\- process — обработка и сохранение числовых данных.

\- analyze — обработка данных и расчёт статистики.

\- stats — расчёт статистики исходных данных.



\## Примеры запуска



\### Фильтрация по диапазону



```powershell

python main.py -i data/values.txt -o data/output.txt --mode process --min-value 10 --max-value 20

```



\### Анализ после удаления выбросов



```powershell

python main.py -i data/values.txt -o data/output.txt --mode analyze --outlier-threshold 50

```



\### Статистика исходных данных



```powershell

python main.py -i data/values.txt -o data/output.txt --mode stats

```



\### Нормализация Min-Max



```powershell

python main.py -i data/values.txt -o data/output.txt --mode analyze --outlier-threshold 50 --normalize minmax --verbose

```



\### Нормализация Z-score



```powershell

python main.py -i data/values.txt -o data/output.txt --mode process --outlier-threshold 50 --normalize zscore

```



\### Справка



```powershell

python main.py --help

```



\## Логирование



Журнал работы программы сохраняется в data/app.log.

Используются уровни DEBUG, INFO, WARNING и ERROR.

Флаг --verbose включает подробный вывод в консоль.



\## Коды завершения



| Код | Значение |

|---|---|

| 0 | Успешное выполнение |

| 1 | Входной файл не найден |

| 2 | Некорректные данные или аргументы |

| 3 | Ошибка работы с файлами |



\## Тестирование



```powershell

python -m pytest -v

```



Проверка покрытия:



```powershell

python -m coverage run --source=src/statscli,main -m pytest

python -m coverage report -m

```



\## Профилирование



Профилирование через cProfile:



```powershell

python -m cProfile -o profile.prof main.py -i data/values.txt -o data/output.txt --mode analyze --outlier-threshold 50 --normalize minmax

```



Просмотр результатов:



```powershell

python -c "import pstats; pstats.Stats('profile.prof').strip\_dirs().sort\_stats('cumulative').print\_stats(15)"

```



Измерение производительности через timeit:



```powershell

python -m timeit -n 100 -r 5 -s "from src.statscli import Dataset; d = Dataset(list(range(10000)))" "d.statistics()"

```



\## Оптимизация



Дисперсия вычисляется один раз.

Стандартное отклонение определяется как квадратный

корень из полученной дисперсии.



Это позволяет избежать повторных вычислений.



\## Автор



Автор: Плюснина Виктория



Группа: ИТ-3



Репозиторий: https://github.com/Viktriti/statistics-cli



Версия: 1.0.0



\## Лицензия



MIT License.

