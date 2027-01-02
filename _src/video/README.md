# Ролик у першому екрані mech.vin (один Passat від фото до прибутку)

Справжній застосунок у демо-режимі: прийняли авто за фото → огляд колодок (фото й голос) → кошторис → клієнт погодив → прибуток.

1. У mechvin-web-v2: `npm run build:native && npx vite preview --outDir dist-native --port 5182` — збірка для телефона, та сама, що в магазинах.
2. `python3 rec.py <мова>` — запис екрана (work/screen-<мова>.mp4 і мітки часу).
3. `python3 compose.py <мова>` — ролик 720×1558 → `video/demo-<мова>.mp4` і постер `demo-poster.jpg`.

Мови: uk ru en pl de cs fr es. `camera.jpg` — кадр камери (авто спереду, номер AX 7781 KB, кнопка затвора).
`plate.py` — як номер AX 7781 KB ставили на фото з Unsplash; фото авто для приймання й фото дефекту беруться з mechvin-web-v2.
