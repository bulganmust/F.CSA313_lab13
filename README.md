# Лаборатори №13 — Автомат тест үүсгэлт

**Оюутан:** Ж.Булган  
**Оюутны код:** B232270062  
**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест  
**Он:** 2026

## 1. Ажлын орчин

Үйлдлийн систем: Ubuntu Linux — WSL2

Python болон сангуудын хувилбарыг дараах
командуудаар тодорхойлсон.

```bash
python3 --version
pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
```

Бодит гаралт:

```text
Python 3.14.4
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

Нотолгоо: [environment.txt](results/environment.txt)

## 2. Лабораторийн зорилго

Нэг Python модуль дээр хайлтад суурилсан,
шинж чанарт суурилсан болон LLM-д суурилсан
автомат тест үүсгэх аргуудыг туршиж,
мөрийн хамралт, салааны хамралт, алдаа
илрүүлэх чадвар болон тестийн чанарыг
харьцуулан судлах.

Туршилтын бай модуль нь calc.py бөгөөд
дараах дөрвөн функцийг агуулна.

- letter_grade()
- gpa()
- scholarship()
- total_score()

Гурван аргыг ижил нөхцөлд харьцуулахын тулд
calc.py эх кодыг лабораторийн турш өөрчлөхгүй.

Starter commit: 88765dc

## A. Pynguin — Хайлтад суурилсан тест үүсгэлт

### A.1. Автомат тест үүсгэх

```bash
export PYNGUIN_DANGER_AWARE=1

pynguin --project-path . \
    --module-name calc \
    --output-path tests_pynguin \
    --maximum-search-time 60 \
    2>&1 | tee results/pynguin-run.txt
```

Хайлтын хугацааны дээд хязгаарыг 60 секундээр
тохируулсан.

Pynguin нийт 23 тест автоматаар үүсгэсэн.

### A.2. Тест ажиллуулах

```bash
pytest tests_pynguin \
    --cov=calc \
    --cov-branch \
    --cov-report=term-missing \
    --cov-report=json:results/cov-pynguin.json \
    2>&1 | tee results/pytest-pynguin.txt
```

Бодит үр дүн:

```text
collected 23 items
23 passed in 0.58s
```

### A.3. Хамралтын хэмжилт

```bash
python covpct.py results/cov-pynguin.json
```

Бодит гаралт:

```text
Line 37/39 = 94.9%
Branch 28/30 = 93.3%
```

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 23 |
| Passed | 23 |
| Failed | 0 |
| Xfailed | 0 |
| Нийт мөр | 39 |
| Хамрагдсан мөр | 37 |
| Line coverage | 94.9% |
| Нийт салаа | 30 |
| Хамрагдсан салаа | 28 |
| Branch coverage | 93.3% |
| Нийлмэл coverage | 94% |
| Хамрагдаагүй мөр | 51, 53 |
| Тестийн хугацаа | 0.58 секунд |

Нотолгооны файлууд:

- [pytest-pynguin.txt](results/pytest-pynguin.txt)
- [cov-pynguin.json](results/cov-pynguin.json)
- [covpct-pynguin.txt](results/covpct-pynguin.txt)

### A.4. Автоматаар үүссэн тестийн шинжилгээ

| Тест | Assertion | Ажиглалт |
|---|---|---|
| test_0 | gpa((69.02,)) == 1.0 | D үнэлгээний голчийг зөв шалгасан |
| test_18 | scholarship(4.0, 0, 0) == 50 | Тэтгэлгийн 50 хувийн нөхцөлийг шалгасан |
| test_21 | total_score болон ValueError | Хэвийн тооцоолол болон хүчингүй оролтыг шалгасан |

Pynguin нь одоогийн эх кодын зан төлөвөөс
assertion автоматаар үүсгэдэг.
Иймээс эх кодод байгаа буруу зан төлөвийг
зөв гэж баталгаажуулах эрсдэлтэй.

Үүссэн 23 тестэд xfail тэмдэглэгээ байхгүй.
Бүх тест амжилттай болсон боловч энэ нь
нуугдсан алдаа байхгүй гэсэн баталгаа биш.

Тэтгэлгийн 100 болон 70 хувийн нөхцөлийг
шалгасан тест үүсээгүй.
Line coverage 94.9%, branch coverage 93.3%
гарсан ч шаардлагын бүрэн зөв байдлыг
баталгаажуулаагүй.

Pynguin-ийн терминалын гаралтын файл хоосон
үүссэн боловч тохиргоо, статистик болон
автоматаар үүсгэсэн тестүүд хадгалагдсан.

Нэмэлт нотолгоо:

- [Pynguin statistics](pynguin-report/statistics.csv)
- [Pynguin configuration](pynguin-report/pynguin-config.txt)
- [Generated tests](tests_pynguin/test_calc.py)


## B. Hypothesis — Property-based testing

### B1. Property тест ба нуугдсан алдаа

Hypothesis ашиглан нийт 25 property тест бичсэн.

Шалгасан шинж чанарууд:

- Range invariant
- Output domain
- Specification oracle
- Exception contract
- Monotonicity
- Metamorphic property
- Business rule

total_score функцийн таван талбар бүрийн
доод болон дээд хязгаарыг тус тусад нь
шалгасан. Нэг талбарт хүчингүй утга үүсгэхдээ
бусад дөрвөн талбарыг хүчинтэй мужид үлдээсэн.

Эхний 12 property тест бүгд амжилттай болсон.

| Үзүүлэлт | Эхний туршилт |
|---|---:|
| Passed | 12 |
| Line coverage | 84.6% |
| Branch coverage | 80.0% |
| Нуугдсан алдаа | Илрээгүй |

Алдааны гэрээг шалгах 13 property тест
нэмсний дараа нуугдсан алдаа илэрсэн.

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 25 |
| Passed | 24 |
| Failed | 1 |
| Хугацаа | 3.24 секунд |
| Нуугдсан алдаа | Илэрсэн |

### Илэрсэн алдаа

Тест: test_lab_above_maximum

Hypothesis shrinking хийж дараах
counterexample-ийг автоматаар олсон.

    att = 0
    lab = 41
    quiz1 = 0
    quiz2 = 0
    exam = 0

Спецификациар лабораторийн оноо 0-40
хооронд байх ёстой. lab=41 үед ValueError
гарах ёстой боловч exception гараагүй.

Бодит алдааны мэдээлэл:

    Failed: DID NOT RAISE ValueError

Hypothesis-ийн тайлбарт calc.py файлын
64-р мөр зөвхөн унасан тестийн үед
гүйцэтгэгдсэн гэж тэмдэглэгдсэн.

Pynguin 94.9% line coverage, 93.3% branch
coverage авсан боловч уг алдааг илрүүлээгүй.
Hypothesis нь спецификацид суурилсан
property ашиглан алдааг илрүүлсэн.

calc.py эх кодыг өөрчлөөгүй.

Нотолгоо:

- [Hypothesis failing test](results/hypothesis-bug.txt)
- [Bug reproduction](results/bug-reproduction.txt)


### B2. Counterexample болон strict xfail

Hypothesis-ийн shrinking үр дүнд илэрсэн
lab=41 оролтыг @example ашиглан тогтмол
regression test болгон хадгалсан.

Мэдэгдэж буй алдаатай тестэд:

    @pytest.mark.xfail(strict=True)

тэмдэглэгээ нэмсэн.

strict=True нь алдаа ирээдүйд засагдаж,
тест амжилттай болсон тохиолдолд XPASS
үүсгэн тестийн багцыг амжилтгүй болгоно.

Эцсийн бодит үр дүн:

    24 passed, 1 xfailed in 2.70s
    Line 39/39 = 100.0%
    Branch 30/30 = 100.0%

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 25 |
| Passed | 24 |
| Xfailed | 1 |
| Failed | 0 |
| Line coverage | 100% |
| Branch coverage | 100% |
| Хамрагдаагүй мөр | 0 |
| Хамрагдаагүй салаа | 0 |
| Нуугдсан алдаа | Илэрсэн |

Pynguin-тэй харьцуулахад line coverage
5.1 нэгж хувиар, branch coverage 6.7
нэгж хувиар өссөн.

Hypothesis нь эх кодын зан төлөвийг
хуулбарлах бус, спецификацийн шинж
чанарыг шалгаснаар нуугдсан алдааг
илрүүлж чадсан.

100% coverage нь бүх мөр болон салааг
гүйцэтгэсэн гэсэн үг боловч бүх боломжит
алдааг илрүүлсэн гэсэн баталгаа биш.

calc.py эх кодыг өөрчлөөгүй.

Нотолгоо:

- [Pytest result](results/pytest-hypothesis.txt)
- [Coverage JSON](results/cov-hypothesis.json)
- [Coverage percentage](results/covpct-hypothesis.txt)


## Нэмэлт даалгавар 1 — Mutation testing

### Ашигласан хэрэгсэл

- Mutmut 3.10.0
- Python 3.14.4
- Target module: calc.py
- Нийт мутаци: 107
- Тестийн багц бүрийг тусад нь ажиллуулсан.
- Туршилт бүрийн өмнө mutation cache устгасан.

### Туршилтын үр дүн

| Арга | Line coverage | Branch coverage | Killed | Survived | Mutation score |
|---|---:|---:|---:|---:|---:|
| Pynguin | 94.9% | 93.3% | 48 | 59 | 44.86% |
| Hypothesis | 100% | 100% | 74 | 33 | 69.16% |
| ChatGPT | 100% | 100% | 82 | 25 | 76.64% |
| Gemini | 100% | 100% | 81 | 26 | 75.70% |

Mutation score = Killed / Total * 100

### Дүгнэлт

Pynguin өндөр coverage авсан боловч 107 мутациас
зөвхөн 48-ыг илрүүлсэн.
Hypothesis нь property-based тестээр 74 мутаци илрүүлсэн.
ChatGPT 82, Gemini 81 мутаци илрүүлсэн.
100% coverage нь бүх алдааг илрүүлэх баталгаа биш.
Спецификацид тулгуурласан assertion болон boundary
тестүүд нь алдаа илрүүлэх чадварыг сайжруулдаг.
Strict xfail тестүүд XPASS болох үед мутацийг
илрүүлэхэд нөлөөлөх боломжтой.
ChatGPT өмнөх Hypothesis туршилтын мэдээллийг мэдэж
байсан нь харьцуулалтын хязгаарлалт юм.
Equivalent mutant байгаа эсэхийг тусад нь тогтоогоогүй.

Бодит үр дүнг results/mutmut-*.txt болон
results/mutmut-*-stats.json файлуудад хадгалсан.

