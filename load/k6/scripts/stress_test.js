import http from 'k6/http';
import { check, sleep } from 'k6';

// Стресс-тест для определения максимальной пропускной способности и точки деградации
export const options = {
    stages: [
        { duration: '10s', target: 10 }, // Плавный вход
        { duration: '15s', target: 25 }, // Увеличение нагрузки до 25 VU
        { duration: '20s', target: 40 }, // Пиковая стресс-нагрузка 40 VU
        { duration: '10s', target: 0 },  // Восстановление
    ],
    thresholds: {
        http_req_duration: ['p(99)<2000'], // В стрессе 99% запросов должны завершаться до 2с
        http_req_failed: ['rate<0.05'],    // Допустимо не более 5% сбоев под экстремальной нагрузкой
    },
};

const BASE_URL = 'https://test.k6.io';

export default function () {
    const res = http.get(`${BASE_URL}/pi.php?decimals=100`);
    check(res, {
        'Стресс: статус 200': (r) => r.status === 200,
    });
    sleep(0.5);
}
