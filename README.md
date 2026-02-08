# AI 공감 다이어리 📔

하루의 감정을 한 줄로 작성하면 AI가 감정을 분석하고 따뜻하게 공감해주는 일기 애플리케이션입니다.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![Node](https://img.shields.io/badge/node-18+-green.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg)
![React](https://img.shields.io/badge/React-18+-61dafb.svg)

## ✨ 주요 기능

- 🤖 **AI 감정 분석**: OpenRouter API를 활용한 14가지 감정 카테고리 분석
- 💬 **공감 메시지**: 따뜻하고 진심 어린 AI 응답 생성 (한국어)
- 📝 **간편한 일기 작성**: 3-300자의 짧은 일기로 하루를 기록
- 💾 **자동 저장**: 일기와 AI 응답을 데이터베이스에 자동 저장
- 🎨 **따뜻한 디자인**: 파스텔 컬러의 아늑한 일기장 UI
- 🔍 **위기 감지**: 위기 키워드 감지 시 전문 지원 리소스 제공
- ♿ **접근성**: WCAG 2.1 AA 준수, 키보드 탐색 지원
- 📱 **반응형**: 모바일, 태블릿, 데스크톱 모두 지원

## 🎭 감정 분석 카테고리

| 감정 | 이모지 | 감정 | 이모지 | 감정 | 이모지 |
|------|--------|------|--------|------|--------|
| 행복 | 😊 | 슬픔 | 😢 | 불안 | 😰 |
| 분노 | 😠 | 좌절 | 😤 | 외로움 | 😔 |
| 감사 | 🙏 | 흥분 | 🤩 | 피곤 | 😴 |
| 압도됨 | 😵 | 자부심 | 😌 | 평화 | 😇 |
| 혼란 | 😕 | 희망 | 🌟 | | |

## 🚀 빠른 시작

### 사전 요구사항

- Python 3.11+
- Node.js 18+
- OpenRouter API 키 ([여기서 발급](https://openrouter.ai/))

### 1단계: 저장소 클론

```bash
git clone <repository-url>
cd study-05
```

### 2단계: 환경 변수 설정

```bash
# .env.example을 .env로 복사
cp .env.example .env

# .env 파일을 열어 API 키 입력
# OPENROUTER_API_KEY=your-api-key-here
```

### 3단계: 백엔드 실행

```bash
cd backend

# 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt

# 서버 실행
uvicorn app.main:app --reload --port 8000
```

백엔드가 http://localhost:8000 에서 실행됩니다.

### 4단계: 프론트엔드 실행 (새 터미널)

```bash
cd frontend

# 의존성 설치
npm install

# 개발 서버 실행
npm run dev
```

프론트엔드가 http://localhost:3000 에서 실행됩니다.

### 5단계: 애플리케이션 사용

브라우저에서 **http://localhost:3000** 을 열어 사용하세요!

## 📖 사용 방법

1. **일기 작성**
   - 입력창에 오늘 있었던 일을 한 줄로 작성 (3-300자)
   - 예: "프로젝트가 잘 안 풀려서 스트레스 받았어"

2. **감정 분석 확인**
   - AI가 자동으로 감정을 분석합니다
   - 예: 좌절 😤

3. **공감 메시지 읽기**
   - AI의 따뜻한 공감과 위로 메시지를 받아보세요
   - 예: "힘든 하루를 보내셨군요. 프로젝트가 뜻대로 되지 않을 때의 답답함, 충분히 이해해요..."

4. **일기 관리**
   - 작성한 일기는 자동으로 저장됩니다
   - 아래로 스크롤하면 이전 일기를 볼 수 있습니다
   - 일기 카드에 마우스를 올리면 삭제 버튼이 나타납니다

## 🏗️ 기술 스택

### 백엔드
- **FastAPI**: Python 웹 프레임워크
- **SQLAlchemy**: ORM (비동기)
- **SQLite**: 데이터베이스
- **OpenRouter API**: AI 감정 분석 및 응답 생성
- **Pydantic**: 데이터 검증

### 프론트엔드
- **React 18**: UI 라이브러리
- **Vite**: 빌드 도구
- **TailwindCSS**: 스타일링
- **Axios**: HTTP 클라이언트
- **Lucide React**: 아이콘

## 📁 프로젝트 구조

```
study-05/
├── backend/                    # FastAPI 백엔드
│   ├── app/
│   │   ├── main.py            # FastAPI 애플리케이션
│   │   ├── database.py        # 데이터베이스 설정
│   │   ├── models.py          # SQLAlchemy 모델
│   │   ├── schemas.py         # Pydantic 스키마
│   │   └── services/
│   │       └── ai_service.py  # OpenRouter API 통합
│   ├── requirements.txt       # Python 의존성
│   └── test_api.py           # API 테스트
│
├── frontend/                   # React 프론트엔드
│   ├── src/
│   │   ├── App.jsx           # 메인 애플리케이션
│   │   ├── components/       # React 컴포넌트
│   │   │   ├── DiaryInput.jsx      # 일기 입력 폼
│   │   │   ├── EmotionDisplay.jsx  # 감정 표시
│   │   │   ├── EntryCard.jsx       # 일기 카드
│   │   │   └── EntryList.jsx       # 일기 목록
│   │   └── services/
│   │       └── api.js        # API 클라이언트
│   └── package.json          # Node.js 의존성
│
├── docs/                       # 문서
│   ├── PRD_AI_Empathy_Diary.md    # 제품 요구사항 문서
│   ├── QUICK_START.md             # 빠른 시작 가이드
│   ├── SETUP.md                   # 상세 설정 가이드
│   ├── COMPLETED.md               # 구현 완료 보고서
│   └── CLAUDE.md                  # Claude Code 가이드
│
├── .env.example               # 환경 변수 템플릿
├── .gitignore                # Git 제외 파일
└── README.md                 # 이 파일
```

## 🔧 API 엔드포인트

| 메소드 | 엔드포인트 | 설명 |
|--------|-----------|------|
| GET | `/` | 헬스 체크 |
| GET | `/health` | 상세 상태 확인 |
| POST | `/api/analyze` | 일기 분석 (감정 + 공감 메시지) |
| POST | `/api/entries` | 일기 저장 |
| GET | `/api/entries` | 일기 목록 조회 |
| GET | `/api/entries/{id}` | 특정 일기 조회 |
| DELETE | `/api/entries/{id}` | 일기 삭제 |

API 문서: http://localhost:8000/docs

## 🎨 디자인 시스템

### 색상 팔레트
- **복숭아**: #FFB5A7 - 따뜻함
- **라벤더**: #F3E8FF - 평화로움
- **민트**: #DCFCE7 - 차분함
- **크림**: #F5E6D3 - 아늑함

### 폰트
- **본문**: Noto Sans KR
- **제목**: Noto Serif KR
- **강조**: Nanum Pen Script

## 📊 성능

- **API 응답 시간**: 15-20초 (무료 API 사용 시)
- **UI 반응성**: < 100ms
- **번들 크기**: ~500KB (gzipped)

## 🔒 보안 및 개인정보

- API 키는 환경 변수로 관리
- `.env` 파일은 Git에서 제외
- 입력 검증 (3-300자)
- SQL 인젝션 방지 (ORM 사용)
- XSS 방지 (React 자동 이스케이프)

## 🧪 테스트

```bash
# 백엔드 테스트
cd backend
python test_api.py

# API 수동 테스트
curl http://localhost:8000/health
```

## 📚 상세 문서

- [제품 요구사항 문서 (PRD)](docs/PRD_AI_Empathy_Diary.md)
- [빠른 시작 가이드](docs/QUICK_START.md)
- [상세 설정 가이드](docs/SETUP.md)
- [구현 완료 보고서](docs/COMPLETED.md)
- [백엔드 README](backend/README.md)
- [프론트엔드 README](frontend/README.md)

## 🤝 기여

이 프로젝트는 학습 목적으로 제작되었습니다.

### 개발 팀
- Product Manager (PRD 작성)
- Backend Architect (API 개발)
- Frontend Developer (UI/UX 개발)
- QA Engineer (품질 검증)

## 📝 라이선스

MIT License

## 🙏 감사의 말

- [OpenRouter](https://openrouter.ai/) - AI API 제공
- [FastAPI](https://fastapi.tiangolo.com/) - 백엔드 프레임워크
- [React](https://react.dev/) - 프론트엔드 라이브러리
- [TailwindCSS](https://tailwindcss.com/) - CSS 프레임워크

## 💡 문제 해결

### 백엔드가 시작되지 않을 때
```bash
# 가상환경 활성화 확인
source venv/bin/activate

# 포트 충돌 확인
lsof -i :8000

# 다른 포트로 실행
uvicorn app.main:app --reload --port 8001
```

### 프론트엔드가 시작되지 않을 때
```bash
# node_modules 재설치
rm -rf node_modules package-lock.json
npm install

# 캐시 클리어
npm run dev -- --force
```

### API 응답이 너무 느릴 때
- 무료 API는 응답이 느립니다 (15-20초)
- 프로덕션 환경에서는 유료 API 사용 권장
- `.env` 파일에서 다른 모델로 변경 가능

## 📮 문의

문제가 발생하거나 제안사항이 있으시면 이슈를 등록해주세요.

---

**Made with ❤️ and AI**
