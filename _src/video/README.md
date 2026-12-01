# Ролик у першому екрані mech.vin (один Passat від фото до прибутку)

1. Зібрати застосунок (mechvin-web-v2: npm run build) і віддати dist на localhost:4320.
2. python3 plate.py — фото Passat спереду з номером AX 7781 KB (work/passat-front.jpg, work/passat-portrait.jpg).
3. python3 rec3.py <мова> — запис екрана з демо (work/screen2-<мова>.mp4 + мітки).
4. python3 compose3.py <мова> — ролик 720×1558 (out/screen-steps-<мова>.mp4) → video/demo-<мова>.mp4 на сайті.

Шляхи в скриптах — з робочого середовища (/home/claude/video); фото дефекту — brake-demo з dist/assets застосунку.
