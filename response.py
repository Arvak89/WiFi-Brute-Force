import httpx
import asyncio


async def check(password):

    url = "http://192.168.4.1/check"


    async with httpx.AsyncClient() as client:
        try:
            print(f"🚀 Отправка запроса с паролем: {password}")

            response = await client.post(url, data=form_data)

            if response.status_code != 401:
                print("\n✅ УСПЕХ! Код ответа отличается от 401.")
                print("==========================================")
                print(f"Статус код: {response.status_code}")
                print("\n--- Заголовки ответа ---")
                for key, value in response.headers.items():
                    print(f"{key}: {value}")
                print("\n--- Тело ответа (HTML/Text) ---")
                print(response.text)
                print("==========================================")
            else:
                print(f"❌ НЕУДАЧА. Сервер вернул статус {response.status_code} (Unauthorized).")

        except httpx.RequestError as exc:
            print(f"🚫 Произошла ошибка при подключении: {exc}")
