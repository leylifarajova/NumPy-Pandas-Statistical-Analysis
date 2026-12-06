# NumPy ilə statistik hesablamalar və Pandas ilə təsviri statistika

## Layihə haqqında
Bu layihədə tələbələrin imtahan nəticələri nümunə məlumat bazası əsasında təhlil olunur. **NumPy** kitabxanası ilə əsas statistik hesablamalar aparılır, **Pandas** ilə isə məlumatlar oxunur, qruplaşdırılır və təsviri statistika əldə edilir.

## Məqsəd
- Məlumatları CSV faylından oxumaq;
- Orta qiymət, median, dispersiya və standart kənarlaşmanı hesablamaq;
- Minimum və maksimum göstəriciləri müəyyən etmək;
- `describe()` vasitəsilə təsviri statistika əldə etmək;
- Fənlər üzrə orta nəticələri müqayisə etmək.

## İstifadə olunan texnologiyalar
- Python 3
- NumPy
- Pandas

## Layihənin strukturu
```text
numpy-pandas-statistics/
├── data/
│   └── imtahan_neticeleri.csv
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Quraşdırılma və işə salınma

1. Layihəni kompüterə endirin və ya klonlayın.
2. Terminalda layihə qovluğuna daxil olun.
3. Lazımi kitabxanaları quraşdırın:

```bash
pip install -r requirements.txt
```

4. Proqramı başladın:

```bash
python main.py
```

## İstifadə olunan statistik göstəricilər

| Göstərici | İzah |
|---|---|
| Orta qiymət (`mean`) | Bütün qiymətlərin cəminin sayına bölünməsi |
| Median (`median`) | Sıralanmış verilənlərin orta qiyməti |
| Dispersiya (`var`) | Qiymətlərin ortadan nə qədər yayıldığını göstərir |
| Standart kənarlaşma (`std`) | Verilənlərin orta qiymət ətrafında yayılmasını ölçür |
| Minimum (`min`) | Ən kiçik qiymət |
| Maksimum (`max`) | Ən böyük qiymət |
| `describe()` | Say, orta, standart kənarlaşma, minimum, kvartillər və maksimum |

## Layihənin nəticəsi
Proqram ümumi imtahan ballarının statistik göstəricilərini hesablayır, fənlər üzrə orta balları göstərir və ən yüksək/ən aşağı nəticələri müəyyən edir. Nəticələr tədris məqsədi üçün hazırlanmış nümunə məlumatlara əsaslanır.

## Müəllif
Tələbə layihəsi — Python və məlumatların statistik təhlili.
