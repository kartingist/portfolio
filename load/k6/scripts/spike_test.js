import http from 'k6/http';
import { check, sleep } from 'k6';

// Спайк-тест: имитация внезапного резкого всплеска трафика (например, Flash Sale)
export const options = {
    stages: [
        { duration: '5s', target: 2 },   // Базовая нагрузка (2 VU)
        { duration: '5s', target: 30 },  // Резкий скачок до 30 VU за 5 секунд!
        { duration: '10s', target: 30 }, // Удержание пика
        { duration: '5s', target: 2 },   // Резкий спад
        { duration: '5s', target: 0 },   // Завершение
    ],
    thresholds: {
        http_req_failed: ['rate<0.02'],
    },
};

const BASE_URL = 'https://test.k6.io';

export default function () {
    const res = http.get(`${BASE_URL}/`);
    check(res, {
        'Спайк: статус 200': (r) => r.status === 200,
    });
    sleep(1);
}
