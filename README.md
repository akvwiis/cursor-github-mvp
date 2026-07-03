# cursor-github-mvp

Небольшой CLI-конвертер единиц: километры в мили и Celsius в Fahrenheit.

## Что делает проект

Скрипт `src/app.py` принимает команду и число, выводит результат конвертации:

- `km` — километры → мили
- `c` — Celsius → Fahrenheit

С версии 0.2.0 (ветка `feature/add-input-validation`) добавлена проверка входных данных: отрицательные километры и температуры ниже абсолютного нуля отклоняются с понятным сообщением об ошибке.

## Как запустить

```bash
python src/app.py km 10
python src/app.py c 25
python src/app.py --help
```

Пример вывода:

```
10 km = 6.21 mi
25 °C = 77.00 °F
```

## Git workflow: ветка → PR → merge

1. Создать ветку от `main`: `git checkout -b feature/...`
2. Внести изменения и закоммитить
3. Запушить ветку на GitHub
4. Открыть **Pull Request** в `main` с кратким описанием
5. Выполнить **Merge pull request** через интерфейс GitHub
6. Синхронизировать локальный репозиторий: `git checkout main && git pull`
