# Bank filiali elektron navbati
 
Bank filialidagi navbatni boshqaradigan sodda konsol dasturi (Python, OOP).
 
## Imkoniyatlar
 
- Mijozga talon berish
- Mijozlarni kelish tartibida chaqirish (FIFO)
- Navbatdagi mijozlarni ko'rish
- Taxminiy, haqiqiy va o'rtacha kutish vaqtini hisoblash
 
## Ishga tushirish
 
Python 3.6 yoki undan yangi versiya kerak. Qo'shimcha kutubxona o'rnatilmaydi.
 
```bash
python bank_navbat.py
```
 
## Menyu
 
| Buyruq | Vazifasi |
|--------|----------|
| 1 | Talon olish |
| 2 | Keyingi mijozni chaqirish |
| 3 | Navbatni ko'rsatish |
| 4 | O'rtacha kutish vaqti |
| 0 | Chiqish |
 
## Tuzilishi
 
- `Talon`: raqam, ism, kelgan vaqt; `kutish_vaqti()` kutilgan soniyalarni qaytaradi.
- `Navbat`: mijozlarni `collections.deque` da saqlaydi; `append()` oxiriga qo'shadi, `popleft()` boshidan oladi.
 
## Kutish vaqti
 
- Taxminiy: oldindagi mijozlar soni × 5 daqiqa (`XIZMAT_DAQIQASI`).
- Haqiqiy: chaqirilgan vaqt − talon olingan vaqt.
 
## Cheklov
 
Ma'lumotlar faqat xotirada saqlanadi, dastur yopilsa o'chib ketadi.
 
