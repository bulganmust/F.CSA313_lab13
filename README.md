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


## Нэмэлт даалгавар 2 — Өөрийн төсөл

### Төслийн танилцуулга

Intercity Carpooling системийн booking_ai.py модулийг
сонгон автомат тестийн гурван аргыг туршсан.

Уг модуль нь хүн болон бараа дайх хүсэлтийг аяллын
төлөв, маршрут, сул суудал, үлдсэн даац болон
оролтын өгөгдлийн төрлөөр шалгадаг.

Эх кодыг өөрчлөлгүй bonus2/ хавтаст хуулж туршсан.

### Туршилтын үр дүн

| Арга | Passed | Line coverage | Branch coverage |
|---|---:|---:|---:|
| Pynguin | 14 | 96.3% | 95.5% |
| Hypothesis | 13 | 100% | 100% |
| ChatGPT | 74 | 100% | 100% |
| Gemini | 97 | 100% | 100% |

Нийт 198 тест 0.62 секундэд амжилттай ажилласан.
Туршсан оролтуудаас спецификацийн зөрчил илрээгүй.

### Хоёр модулийн харьцуулалт

| Арга | calc.py Line | calc.py Branch | booking_ai.py Line | booking_ai.py Branch |
|---|---:|---:|---:|---:|
| Pynguin | 94.9% | 93.3% | 96.3% | 95.5% |
| Hypothesis | 100% | 100% | 100% | 100% |
| ChatGPT | 100% | 100% | 100% | 100% |
| Gemini | 100% | 100% | 100% | 100% |

Pynguin эх кодын үйлдлийг автоматаар судалж тест
үүсгэсэн боловч booking_ai.py-ийн 13-р мөрийг
хамарч чадаагүй.

Hypothesis нь багтаамжийн хязгаар, буруу өгөгдөл,
маршрут болон boolean invariant-ийг шалгасан.

ChatGPT болон Gemini нь бизнесийн шаардлагад
тулгуурласан normal, boundary, invalid тестүүд
үүсгэж 100% coverage авсан.

Gemini туслах _is_valid_number функцийг шууд
тестэлсэн бол ChatGPT үндсэн request_allowed
функцээр дамжуулан шалгасан.

ChatGPT өмнөх туршилтын мэдээллийг мэдэж байсан.
Тестийн тоо их байх нь чанар өндөр гэсэн баталгаа биш.
Booking_ai.py дээр mutation score хэмжээгүй тул
алдаа илрүүлэх чадварыг тоогоор эрэмбэлээгүй.

Бүх тест, prompt, coverage болон бодит гаралтыг
bonus2/ хавтаст хадгалсан.


## C — AI-assisted test generation

ChatGPT GPT-6.2 болон Google Gemini ашиглан
ижил эх код, спецификаци, үндсэн prompt өгч
pytest тестүүд үүсгэсэн.

### Эхний туршилт

| AI | Passed | Failed | Line | Branch |
|---|---:|---:|---:|---:|
| ChatGPT | 74 | 2 | 100% | 100% |
| Gemini | 83 | 2 | 100% | 100% |

### Алдааны ангилал

| AI | Test case | Алдаа | Ангилал | Авсан арга хэмжээ |
|---|---|---|---|---|
| ChatGPT | lab=41 | ValueError гараагүй | Кодын алдаа | Strict xfail |
| ChatGPT | lab=50, total=110 | ValueError гараагүй | Кодын алдаа | Strict xfail |
| Gemini | lab=40.1 | ValueError гараагүй | Кодын алдаа | Strict xfail |
| Gemini | lab=45, total=105 | ValueError гараагүй | Кодын алдаа | Strict xfail |

Эхний туршилтын дөрвөн failure нь AI hallucination
биш, спецификацийн бодит зөрчил байсан.

### Coverage iteration

Эхний туршилтаар хоёр AI хоёулаа 100% line болон
branch coverage авсан тул missing line байгаагүй.

Иймээс хоёр дахь prompt-оор boundary болон
specification-based assertion-уудыг сайжруулсан.

ChatGPT 16, Gemini 30 нэмэлт тестийн тохиолдол
үүсгэсэн.

| AI | Before tests | After tests | Passed | Xfailed | Line | Branch |
|---|---:|---:|---:|---:|---:|---:|
| ChatGPT | 76 | 92 | 90 | 2 | 100% | 100% |
| Gemini | 85 | 115 | 111 | 4 | 100% | 100% |

ChatGPT-ийн нэмэлт бутархай онооны тестүүдэд
дүнгийн босгыг тасралтгүй тоон интервал гэж үзсэн.

Prompt болон AI-ийн мэдээллийг prompts/ хавтаст,
coverage JSON болон pytest гаралтыг results/
хавтаст хадгалсан.

## Үндсэн туршилтын нэгдсэн харьцуулалт

| Арга | Line | Branch | Hidden bug found | Mutation score |
|---|---:|---:|---|---:|
| Pynguin | 94.9% | 93.3% | Үгүй | 44.86% |
| Hypothesis | 100% | 100% | Тийм | 69.16% |
| ChatGPT | 100% | 100% | Тийм | 76.64% |
| Gemini | 100% | 100% | Тийм | 75.70% |

Үндсэн тест: 255
Passed: 248
Xfailed: 7
Unexpected failed: 0

Нэмэлт 2-ын тест: 198
Passed: 198
Failed: 0

Нийт: 453 тест, 446 passed, 7 xfailed.

## Эцсийн дүгнэлт

1. Pynguin нь богино хугацаанд автомат regression
   тест үүсгэж өндөр coverage авах боломж олгосон.
2. Гэвч одоогийн кодын буруу үйлдлийг зөв үр дүн
   мэт assertion-д хадгалах эрсдэлтэй.
3. Hypothesis нь спецификацид тулгуурласан property
   ашиглан lab=41 гэсэн counterexample илрүүлсэн.
4. ChatGPT болон Gemini нь normal, boundary,
   invalid input тестүүдээр мөн уг алдааг илрүүлсэн.
5. AI-ийн үүсгэсэн тестийг хүний хяналт болон
   спецификацитай тулгаж баталгаажуулах шаардлагатай.
6. Лекц 9, 11-ийн coverage болон mutation testing-ийн
   ойлголтуудын дагуу өндөр coverage нь алдаа
   илрүүлэх чадварын бүрэн баталгаа биш.
7. Mutation testing-ээр 100% coverage бүхий
   багцууд ч бүх мутацийг илрүүлээгүй.
8. Өөрийн Carpooling төсөл дээр property-based
   тестийг багтаамж, маршрут, төлөвийн бизнесийн
   дүрмийг шалгахад ашиглах боломжтой.
9. Автомат тест үүсгэлт, property-based тест,
   AI-assisted тестийг хослуулах нь илүү үр дүнтэй.
10. Туршилтын турш calc.py эх кодыг өөрчлөөгүй
    бөгөөд илэрсэн алдааг strict xfail-аар хадгалсан.

