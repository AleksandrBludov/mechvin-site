# Збірка сайту mech.vin

- `shoot.py <lang> <out>` — знімки застосунку (демо) однією мовою; потрібен `vite preview --port 4320` з репозиторію застосунку.
  Українські знімки кладуться в `img/`, інші мови — в `img/<lang>/`.
- `og_langs.py` — картинки для превʼю посилань `img/og.jpg`, `img/og-<lang>.jpg`.
- `build.py` — сторінки `/` (uk), `/ru/`, `/en/`, `/pl/`, `/de/`, `/cs/`, `/fr/`, `/es/` з текстів `strings_a.py` і `strings_b.py`.
  Стилі й іконки беруться з `base.html`.
- `../build_privacy.py` — політика конфіденційності (ua, ru, en).
