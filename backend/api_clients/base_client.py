import json
import logging
import allure
import requests
import curlify
from requests.adapters import HTTPAdapter
from urllib3.util import Retry
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)

class BaseApiClient:
    """
    Базовый HTTP-клиент с автоматическими вложениями в Allure-отчет,
    структурированным логированием, политикой повторных попыток (Retry)
    и управлением жизненным циклом сессий.
    """
    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        
        # Настройка стратегии повторных запросов (Retry) при сетевых сбоях
        retry_strategy = Retry(
            total=3,
            backoff_factor=0.5,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS", "POST", "PUT", "PATCH", "DELETE"]
        )
        adapter = HTTPAdapter(max_retries=retry_strategy, pool_connections=10, pool_maxsize=10)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        
        # Стандартные заголовки для предотвращения зависания keep-alive соединений
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) QA-Automation-Portfolio/1.0",
            "Accept": "application/json",
            "Connection": "close"
        })

    def _attach_request_response(self, response: requests.Response) -> None:
        """Прикрепляет подробные данные запроса и ответа к отчету Allure."""
        req = response.request
        try:
            curl_cmd = curlify.to_curl(req)
        except Exception:
            curl_cmd = f"{req.method} {req.url}"

        # Формирование информации о запросе
        req_body = req.body.decode("utf-8") if isinstance(req.body, bytes) else str(req.body or "")
        req_info = (
            f"МЕТОД: {req.method}\n"
            f"URL: {req.url}\n"
            f"ЗАГОЛОВКИ:\n{json.dumps(dict(req.headers), indent=2, ensure_ascii=False)}\n\n"
            f"ТЕЛО ЗАПРОСА:\n{req_body}\n\n"
            f"ВОСПРОИЗВЕДЕНИЕ (cURL):\n{curl_cmd}"
        )
        allure.attach(
            req_info,
            name=f"HTTP Запрос: {req.method} {req.url}",
            attachment_type=allure.attachment_type.TEXT
        )

        # Формирование информации об ответе
        resp_body = response.text
        try:
            formatted_json = json.dumps(response.json(), indent=2, ensure_ascii=False)
            resp_content = formatted_json
        except Exception:
            resp_content = resp_body

        resp_info = (
            f"СТАТУС-КОД: {response.status_code}\n"
            f"ВРЕМЯ ОТКЛИКА: {response.elapsed.total_seconds():.3f}с\n"
            f"ЗАГОЛОВКИ ОТВЕТА:\n{json.dumps(dict(response.headers), indent=2, ensure_ascii=False)}\n\n"
            f"ТЕЛО ОТВЕТА:\n{resp_content}"
        )
        allure.attach(
            resp_info,
            name=f"HTTP Ответ: [{response.status_code}] {req.url}",
            attachment_type=allure.attachment_type.TEXT
        )

    def request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        json_data: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs
    ) -> requests.Response:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        logger.info(f"Отправка запроса [{method.upper()}] по адресу: {url}")
        
        with allure.step(f"HTTP {method.upper()} {endpoint}"):
            response = self.session.request(
                method=method,
                url=url,
                params=params,
                data=data,
                json=json_data,
                headers=headers,
                timeout=kwargs.pop("timeout", self.timeout),
                **kwargs
            )
            self._attach_request_response(response)
            logger.info(f"Получен ответ со статусом: {response.status_code} для [{method.upper()}] {url}")
            return response

    def get(self, endpoint: str, **kwargs) -> requests.Response:
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs) -> requests.Response:
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs) -> requests.Response:
        return self.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint: str, **kwargs) -> requests.Response:
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs) -> requests.Response:
        return self.request("DELETE", endpoint, **kwargs)
