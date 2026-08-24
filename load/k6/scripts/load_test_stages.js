import http from 'k6/http';
import { check, group, sleep } from 'k6';
import { Trend, Rate } from 'k6/metrics';

// Кастомные бизнес-метрики производительности
const productSearchTrend = new Trend('custom_product_search_duration');
const errorRate = new Rate('custom_error_rate');

export const options = {
    // Ступенчатый профиль нагрузки (Ramp-up -> Sustained -> Ramp-down)
    stages: [
        { duration: '10s', target: 10 }, // Разгон до 10 виртуальных пользователей
        { duration: '20s', target: 10 }, // Удержание стабильной нагрузки 10 VU
        { duration: '5s', target: 0 },   // Плавное снижение нагрузки до 0
    ],
    thresholds: {
        // SLA: 95% запросов быстрее 600ms, 99% быстрее 1200ms
        http_req_duration: ['p(95)<600', 'p(99)<1200'],
        // Ошибки не должны превышать 1%
        http_req_failed: ['rate<0.01'],
        // Проверка времени поиска
        custom_product_search_duration: ['p(95)<700'],
        custom_error_rate: ['rate<0.01'],
    },
};

const BASE_URL = 'https://dummyjson.com';
const HEADERS = {
    'Content-Type': 'application/json',
    'User-Agent': 'k6-Load-Testing-Portfolio/1.0',
};

export default function () {
    // Группа 1: Просмотр каталога товаров
    group('1. Каталог товаров', function () {
        const res = http.get(`${BASE_URL}/products?limit=10`, { headers: HEADERS });
        const success = check(res, {
            'Каталог: статус 200': (r) => r.status === 200,
            'Каталог: вернулось 10 товаров': (r) => JSON.parse(r.body).products.length === 10,
        });
        errorRate.add(!success);
    });
    sleep(1);

    // Группа 2: Поиск товаров по ключевому слову
    group('2. Поиск товаров', function () {
        const query = 'phone';
        const start = new Date();
        const res = http.get(`${BASE_URL}/products/search?q=${query}`, { headers: HEADERS });
        productSearchTrend.add(new Date() - start);

        const success = check(res, {
            'Поиск: статус 200': (r) => r.status === 200,
            'Поиск: есть результаты': (r) => JSON.parse(r.body).products.length > 0,
        });
        errorRate.add(!success);
    });
    sleep(1.5);

    // Группа 3: Добавление товара в корзину (POST)
    group('3. Добавление в корзину', function () {
        const payload = JSON.stringify({
            userId: 1,
            products: [{ id: 1, quantity: 2 }],
        });
        const res = http.post(`${BASE_URL}/carts/add`, payload, { headers: HEADERS });
        const success = check(res, {
            'Корзина: статус 200 или 201': (r) => r.status === 200 || r.status === 201,
            'Корзина: корректный userId': (r) => JSON.parse(r.body).userId === 1,
        });
        errorRate.add(!success);
    });
    sleep(1);
}
