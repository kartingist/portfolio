import http from 'k6/http';
import { check, sleep } from 'k6';

// Конфигурация минимального Smoke-теста
export const options = {
    vus: 1, // 1 виртуальный пользователь
    duration: '15s', // длительность 15 секунд
    thresholds: {
        // 95% запросов должны выполняться быстрее 500ms
        http_req_duration: ['p(95)<500'],
        // Допустимый процент ошибок < 1%
        http_req_failed: ['rate<0.01'],
    },
};

const BASE_URL = 'https://test.k6.io';

export default function () {
    // 1. Проверка главной страницы
    const resHome = http.get(`${BASE_URL}/`);
    check(resHome, {
        'Главная страница: статус 200': (r) => r.status === 200,
        'Главная страница: тело не пустое': (r) => r.body.length > 0,
    });
    sleep(1);

    // 2. Проверка страницы контактов
    const resContacts = http.get(`${BASE_URL}/contacts.php`);
    check(resContacts, {
        'Контакты: статус 200': (r) => r.status === 200,
    });
    sleep(1);

    // 3. Проверка новостей
    const resNews = http.get(`${BASE_URL}/news.php`);
    check(resNews, {
        'Новости: статус 200': (r) => r.status === 200,
    });
    sleep(1);
}
