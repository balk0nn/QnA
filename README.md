# QnA
**Небольшое приложение для постинга вопросов и овтетов на них**

## Сборка
```cmd  
git clone <repository-URL>  
cd QnA  
docker-compose up --build 
```

## Запуск тестов
```cmd
docker-compose exec web pytest -q
```

## Запросы:
 - Получить список вопросов:
   ```cmd
   Invoke-RestMethod http://localhost:8000/questions/
   ```
 - Получить вопрос по id:
   ```cmd
   Invoke-RestMethod http://localhost:8000/questions/<id>
   ```
 - Создать вопрос:
   ```cmd
   Invoke-RestMethod `
    -Uri "http://localhost:8000/questions/" `
    -Method POST `
    -ContentType "application/json" `
    -Body '{ "text": "Что такое FastAPI?" }'
   ```
 - Удалить вопрос по id:
   ```cmd
   Invoke-RestMethod `
    -Uri "http://localhost:8000/questions/<id>" `
    -Method DELETE
   ```
 - Получить ответы на вопрос по id:
   ```cmd
   Invoke-RestMethod http://localhost:8000/questions/<id>/answers
   ```
- Создать ответ на вопрос
   ```cmd
   Invoke-RestMethod `
    -Uri "http://localhost:8000/questions/<id>/answers" `
    -Method POST `
    -ContentType "application/json" `
    -Body '{ "user_id": "<user_id>", "text": "<your_answer>" }'
   ```
