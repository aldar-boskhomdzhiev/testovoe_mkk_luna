#!/bin/bash

echo "Применение миграций..."
alembic upgrade head || echo "Предупреждение: миграции уже применены или ошибка при применении"

echo "Загрузка начальных данных..."
PGPASSWORD=$POSTGRES_PASSWORD psql -h "$POSTGRES_HOST" -U "$POSTGRES_USER" -d "$POSTGRES_DB" -f /app/init_data.sql 2>/dev/null || echo "Предупреждение: данные уже загружены или ошибка при загрузке"

echo "Запуск приложения..."
exec "$@"

