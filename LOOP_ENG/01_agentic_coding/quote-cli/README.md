# quote-cli

무작위 명언을 출력하는 간단한 명령줄 프로그램입니다.
명언은 `quotes.json`에 저장되어 있으며, 전체 목록을 출력할 수도 있습니다.

## 설치 방법

Python 3가 필요합니다. 프로그램은 표준 라이브러리만 사용하므로 실행에 필요한 추가 패키지는 없습니다.
테스트를 실행하려면 가상환경을 만들고 pytest를 설치합니다.

Windows (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install pytest
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install pytest
```

> `marp_slide` 저장소 최상위에 이미 `venv`가 있다면 새로 만들지 않고 `..\..\..\venv\Scripts\Activate.ps1`로 활성화해도 됩니다.

## 실행 예시

무작위 명언 한 개 출력 (실행할 때마다 결과가 달라집니다):

```console
$ python quote.py
"아는 것이 힘이다." - 프랜시스 베이컨
```

전체 목록 출력:

```console
$ python quote.py --list
1. "너 자신을 알라." - 델포이 신전의 격언
2. "나는 생각한다, 고로 존재한다." - 르네 데카르트
3. "아는 것이 힘이다." - 프랜시스 베이컨
4. "천 리 길도 한 걸음부터 시작된다." - 노자
5. "배우고 때때로 익히면 또한 기쁘지 아니한가." - 공자
6. "내가 더 멀리 보았다면, 그것은 거인들의 어깨 위에 서 있었기 때문이다." - 아이작 뉴턴
7. "섣부른 최적화는 모든 악의 근원이다." - 도널드 커누스
8. "말은 쉽다. 코드를 보여 달라." - 리누스 토르발스
```

도움말 출력:

```bash
python quote.py --help
```

## 명언 추가

`quotes.json` 배열에 `text`와 `author`를 가진 항목을 추가합니다. 파일은 UTF-8로 저장해야 합니다.

```json
{"text": "명언 내용", "author": "말한 사람"}
```

## 테스트 실행

```bash
python -m pytest test_quote.py -v
```

## 파일 구성

| 파일 | 설명 |
|---|---|
| `quote.py` | 명언을 출력하는 프로그램 |
| `quotes.json` | 명언 데이터 |
| `test_quote.py` | pytest 테스트 |
