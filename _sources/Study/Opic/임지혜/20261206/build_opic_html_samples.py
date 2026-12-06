#!/usr/bin/env python3
"""
Generates 3 distinct interactive OPIc Free Time Speaking Trainer HTML samples
(with Web Speech TTS, 75s/95s timer, 3-Combo scripts, Konglish->AL flashcards,
irregular verb quiz, and 7-point penalty checklist) + desktop/mobile comparison viewer.
"""
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUT_DIR = BASE_DIR / "html_samples"
OUT_DIR.mkdir(parents=True, exist_ok=True)

THEMES = {
    "cobalt": {
        "file": "sample_1_designprompts_cobalt.html",
        "title": "1️⃣ DesignPrompts Cobalt Editorial",
        "vars": """
          --bg: #ffffff; --surface: #f7f6f6; --surface-2: #f4f6ff; --border: #e0e0df;
          --text: #201f20; --text-2: #494949; --muted: #606060;
          --accent: #2e5bff; --accent-text: #fcfcfd; --accent-soft: #eef2ff;
          --warn-bg: #fff7ed; --warn-border: #ea580c; --warn-text: #9a3412;
          --ok-bg: #ecfdf5; --ok-text: #047857;
          --inv-bg: #141314; --inv-text: #fcfcfd;
          --radius: 8px; --btn-radius: 9999px;
          --font-head: 'Host Grotesk', 'Pretendard', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
          --font-body: 'Host Grotesk', 'Pretendard', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
        """,
    },
    "warm_notebook": {
        "file": "sample_2_warm_study_notebook.html",
        "title": "2️⃣ Warm Study Notebook (종이 단어장)",
        "vars": """
          --bg: #f7f4ee; --surface: #ffffff; --surface-2: #fffbeb; --border: #e5dfd3;
          --text: #1c1917; --text-2: #44403c; --muted: #78716c;
          --accent: #b45309; --accent-text: #ffffff; --accent-soft: #fef3c7;
          --warn-bg: #fef2f2; --warn-border: #dc2626; --warn-text: #991b1b;
          --ok-bg: #f0fdf4; --ok-text: #15803d;
          --inv-bg: #292524; --inv-text: #fafaf9;
          --radius: 12px; --btn-radius: 10px;
          --font-head: Georgia, 'Nanum Myeongjo', 'Apple SD Gothic Neo', serif;
          --font-body: 'Apple SD Gothic Neo', 'Malgun Gothic', -apple-system, sans-serif;
        """,
    },
    "midnight_focus": {
        "file": "sample_3_midnight_focus_trainer.html",
        "title": "3️⃣ Midnight Focus Trainer (다크 몰입)",
        "vars": """
          --bg: #0b1120; --surface: #131c31; --surface-2: #172554; --border: #26344d;
          --text: #f8fafc; --text-2: #cbd5e1; --muted: #94a3b8;
          --accent: #38bdf8; --accent-text: #0b1120; --accent-soft: rgba(56,189,248,0.14);
          --warn-bg: rgba(245,158,11,0.12); --warn-border: #f59e0b; --warn-text: #fbbf24;
          --ok-bg: rgba(16,185,129,0.14); --ok-text: #34d399;
          --inv-bg: #1e293b; --inv-text: #f8fafc;
          --radius: 12px; --btn-radius: 10px;
          --font-head: 'Host Grotesk', 'Pretendard', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
          --font-body: 'Pretendard', 'Apple SD Gothic Neo', 'Malgun Gothic', -apple-system, sans-serif;
        """,
    },
}

DATA_JSON = json.dumps(
    {
        "combos": [
            {
                "id": "q1",
                "badge": "Q1 · 묘사 (현재 시제)",
                "question": "I'd like to know what you usually do in your free time. What kinds of activities do you enjoy these days? What makes you enjoy those activities? Who do you usually spend your free time with?",
                "tip": "에바의 꼬리 질문 하나하나에 다 답할 필요 없음! 주제(자유시간) + 시제(현재)만 맞히고 본인에게 편한 모듈 1~2개만 골라 IH 5~7문장 / AL 10문장 내외로 유창하게 말하세요.",
                "chunks": [
                    {
                        "label": "도입 · 필러",
                        "en": "You know, that's a great question. First of all, I absolutely love having free time. Let's say, as soon as Friday evening comes around, I already start feeling excited.",
                        "ko": "정말 좋은 질문이네요. 우선 저는 자유시간 갖는 걸 정말 좋아해요. 예를 들어 금요일 저녁만 다가와도 벌써 설레기 시작하거든요.",
                    },
                    {
                        "label": "모듈 A · 집콕 & 넷플릭스",
                        "en": "One of my favorite things to do is like order delivery food and watch Netflix. There's something incredibly relaxing about enjoying my favorite TV shows at home. These days, I'm actually obsessed with a cooking competition show called Culinary Class Wars. I've been binge-watching it, and it keeps me on the edge of my seat.",
                        "ko": "제가 가장 좋아하는 것 중 하나는 배달 음식 시켜 먹고 넷플릭스 보는 거예요. 집에서 좋아하는 쇼를 보는 데는 정말 편안해지는 매력이 있거든요. 요즘엔 흑백요리사에 완전히 꽂혀서 정주행 중인데, 손에 땀을 쥐게 해요.",
                    },
                    {
                        "label": "모듈 B · 주말 꿀늦잠 & 혼자 재충전",
                        "en": "Other than Netflix, to be honest, I'm really sick and tired of waking up early every single morning. So on Saturdays, I intentionally sleep in and take my time. Spending quiet time alone gives me enough personal space to recharge.",
                        "ko": "넷플릭스 말고도 솔직히 매일 아침 일찍 일어나는 게 너무 지긋지긋해요. 그래서 토요일에는 일부러 늦잠 자고 여유를 부려요. 혼자 조용히 시간을 보내면 재충전할 개인적인 여유가 생기거든요.",
                    },
                    {
                        "label": "모듈 C · 친구와 카페 & 마무리",
                        "en": "However, I also love meeting my friends at cozy cafes with a nice atmosphere and enjoying tasty food together. Actually, I do quite a few things in my free time, so it's hard to list them all at once. After spending quality time like that, I feel fully recharged and ready to get back to work.",
                        "ko": "하지만 분위기 좋은 아늑한 카페에서 친구들을 만나 맛있는 음식을 먹는 것도 좋아해요. 사실 자유시간에 하는 게 꽤 많아서 한 번에 다 나열하기 힘드네요. 그렇게 알찬 시간을 보내고 나면 완전히 재충전되어 다시 일할 힘이 생겨요.",
                    },
                ],
            },
            {
                "id": "q2",
                "badge": "Q2 · 비교 (과거·현재·현재완료)",
                "question": "What is the biggest difference between how you used to spend your free time as a child and how you spend it now? How has your free time changed?",
                "tip": "채점관은 '과거 시제(rode, hung out) + 현재 시제 + 현재완료(have definitely changed over the years) + 주어 다변화(동명사 주어)'를 평가합니다!",
                "chunks": [
                    {
                        "label": "도입",
                        "en": "Well, I'd say the way I spent my free time as a child was completely different from how I spend it now.",
                        "ko": "음, 어렸을 때 자유시간을 보내던 방식은 지금과는 완전히 달랐다고 말할 수 있어요.",
                    },
                    {
                        "label": "과거 · 어린 시절 (동명사 주어 + 불규칙 과거)",
                        "en": "You know, back then, I had so much free time. After school, hanging out with my friends was the happiest part of my day. We went to the playground and rode playground equipment, and one of my favorite ways to spend my free time was riding bikes in the park. Looking back, I was genuinely happy during those days. Talking about it now makes me miss my childhood friends. Whenever I hung out with my hilarious friend, I couldn't stop laughing.",
                        "ko": "그 당시에는 자유시간이 정말 많았거든요. 방과 후에 친구들과 어울리는 게 하루 중 가장 행복한 시간이었어요. 놀이터 기구도 타고 공원에서 자전거 타는 걸 제일 좋아했죠. 돌이켜보면 그때 정말 진심으로 행복했어요. 웃긴 친구랑 어울릴 때마다 웃음을 멈출 수가 없었죠.",
                    },
                    {
                        "label": "현재 · 성인의 피로 & 혼자 휴식",
                        "en": "But these days, things are very different. I tend to spend much more time by myself than I used to. My work has been pretty demanding and stressful lately, so after work I often feel worn out, exhausted, and drained. Sometimes, all I wanna do is just lie down, kick back, and do nothing.",
                        "ko": "하지만 요즘은 상황이 많이 달라요. 예전보다 혼자 보내는 시간이 훨씬 많은 편이에요. 요즘 일이 꽤 벅차고 스트레스가 많아서 퇴근하면 육체적으로나 감정적으로 완전히 방전돼요. 가끔은 그냥 누워서 아무것도 안 하고 푹 쉬고만 싶어요.",
                    },
                    {
                        "label": "마무리 · 현재완료 치트키",
                        "en": "Overall, as I get older, I want my free time to be more relaxing and recharging rather than just having fun. So yeah, I'd have to say my priorities have definitely changed over the years.",
                        "ko": "전반적으로 나이가 들수록 그저 노는 것보다 편안하고 재충전되는 자유시간을 원하게 돼요. 그래서 세월이 지나며 제 우선순위가 확실히 바뀌었다고 할 수 있겠네요.",
                    },
                ],
            },
            {
                "id": "q3",
                "badge": "Q3 · 최근 경험 (과거 시제)",
                "question": "Tell me about something you did in your free time recently. Where did you go, what did you do, and who were you with? Why was it memorable?",
                "tip": "대단한 사건을 지어내지 마세요! '지쳐서 동네 공원 벤치에 앉아 멍때렸는데 너무 좋았다'처럼 단순하지만 과거 시제(went, grabbed, sat, watched, felt)가 정확한 스토리가 AL을 받습니다.",
                "chunks": [
                    {
                        "label": "도입 & 번아웃 배경",
                        "en": "Oh, I've got a pretty good one to share. A couple of weeks ago, on a Saturday afternoon, I decided to take a short break from my hectic routine. I had been extremely busy and stressed out because of work, so honestly, I was running on empty and completely burned out.",
                        "ko": "오, 공유할 만한 꽤 괜찮은 경험이 있어요. 몇 주 전 토요일 오후에 정신없는 일상에서 잠깐 쉬기로 했어요. 일 때문에 극도로 바쁘고 스트레스를 받아서 솔직히 에너지가 바닥나고 완전히 번아웃 상태였거든요.",
                    },
                    {
                        "label": "장소 & 날씨 묘사",
                        "en": "So I went to a park near my house by myself. It wasn't anything fancy or special, just a quiet neighborhood park with trees, a small walking trail, and a few benches. The weather was slightly chilly, but the sunlight was warm and comforting.",
                        "ko": "그래서 혼자 집 근처 공원에 갔어요. 거창하거나 특별한 곳은 아니었고, 나무와 작은 산책로, 벤치 몇 개가 있는 조용한 동네 공원이었죠. 날씨는 살짝 쌀쌀했지만 햇살은 따뜻하고 포근했어요.",
                    },
                    {
                        "label": "행동 & 내면 변화 (과거 시제 집중)",
                        "en": "I grabbed an iced coffee and just sat on a bench doing absolutely nothing — no phone, no music, no distractions. I just watched people walking their dogs and kids riding bikes. At first, I felt a little bit restless because I'm so used to constantly checking my phone. But after a while, my mind slowly cleared up.",
                        "ko": "아이스 커피를 하나 사서 폰도 음악도 방해 요소도 없이 그냥 벤치에 앉아 아무것도 안 했어요. 강아지 산책시키는 사람들과 자전거 타는 아이들을 구경했죠. 처음엔 계속 폰 보는 데 익숙해서 살짝 안절부절못했는데, 잠시 후 머리가 서서히 맑아졌어요.",
                    },
                    {
                        "label": "기억에 남은 이유 · AL 강조 패턴",
                        "en": "What made it memorable wasn't the activity, because honestly, I didn't really do anything. It was just the feeling. For the first time in a long time, I felt like I was truly breathing and recharging. That quiet afternoon reminded me that sometimes doing nothing is exactly what I need.",
                        "ko": "기억에 남았던 이유는 활동 그 자체가 아니라 바로 그 '느낌'이었어요. 정말 오랜만에 진짜 숨 쉬고 재충전하는 기분이 들었거든요. 그 조용한 오후 덕분에 가끔은 아무것도 안 하는 게 딱 내가 필요한 일이라는 걸 깨달았어요.",
                    },
                ],
            },
        ],
        "cards": [
            {"bad": "take a rest (의사 처방 말투)", "good": "get some rest / take a break / rest up", "note": "일상 대화에서는 get some rest!"},
            {"bad": "have a dinner appointment", "good": "have a dinner plan", "note": "사적인 약속은 plan"},
            {"bad": "I cook very well", "good": "I'm a good cook / I'm savvy with cooking", "note": "AL 원어민 표현"},
            {"bad": "I usually / I often (반복)", "good": "I tend to ~ / One of my favorite things to do is ~", "note": "주어·패턴 다변화"},
            {"bad": "for example / furthermore", "good": "Let's say, ~ / Other than ~ / On top of that", "note": "구어체 자연스러운 전환"},
            {"bad": "wake up late / oversleep(지각)", "good": "intentionally sleep in and take my time", "note": "주말 꿀늦잠 표현"},
            {"bad": "delicious (매번 과장)", "good": "tasty", "note": "일상적 '맛있는'은 tasty"},
            {"bad": "I'm very tired", "good": "worn out (육체) / exhausted & drained (감정)", "note": "피로감 AL 어휘"},
            {"bad": "I'm very busy", "good": "hectic routine / demanding and stressful", "note": "직장인 바쁨 묘사"},
            {"bad": "very hot / very good", "good": "intense / incredibly relaxing / breathtaking", "note": "형용사·부사 점수 UP"},
            {"bad": "at that time (반복)", "good": "Back then / Looking back", "note": "과거 회상 필수 연결"},
            {"bad": "have a good time", "good": "spend quality time / feel fully recharged", "note": "여가 마무리 치트키"},
            {"bad": "do nothing (단조로움)", "good": "kick back and do nothing", "note": "푹 쉬다 원어민 숙어"},
            {"bad": "go to a Japanese hagwon", "good": "take a Japanese class / lesson", "note": "Sympathetic listener 탈출"},
            {"bad": "go to the hospital (동네의원)", "good": "see my doctor / doctor's office", "note": "hospital은 대형 수술 병원"},
            {"bad": "It was very special because...", "good": "What made it memorable wasn't ~, it was ~", "note": "청자 끌어당김 AL 패턴"},
        ],
        "pronunciations": [
            {"word": "especially", "ipa": "[ɪˈspeʃəli]", "tip": "'에스페셜리' X ➔ '이-스페셜리' 강세는 spe!"},
            {"word": "focus", "ipa": "[ˈfoʊkəs]", "tip": "모음 [oʊ] 분명히! 잘못 발음하면 비속어 오해 주의"},
            {"word": "cozy", "ipa": "[ˈkoʊzi]", "tip": "'코지' — 아늑한 카페/집 묘사 필수 형용사"},
            {"word": "atmosphere", "ipa": "[ˈætməsfɪr]", "tip": "'애트머스피어' — 앳모스피어 X, 강세는 첫 음절!"},
        ],
        "quiz": [
            {"q": "1. '자전거/놀이기구를 탔다' — ride의 불규칙 과거형은?", "opts": ["rided", "rode", "ridden", "road"], "ans": 1, "exp": "ride → rode! 입에서 바로 나오지 않으면 시험장에서 현재시제로 말하게 됩니다."},
            {"q": "2. '친구와 어울렸다' — hang out의 불규칙 과거형은?", "opts": ["hanged out", "hang out", "hung out", "hinged out"], "ans": 2, "exp": "hang out → hung out! ('놀다'보다 '시간을 보내다' 뉘앙스)"},
            {"q": "3. '벤치에 앉았다' — sit의 과거형과 '입었다' wear의 과거형 짝은?", "opts": ["sitted / weared", "sat / wore", "set / worn", "sat / weared"], "ans": 1, "exp": "sit → sat, wear → wore! 패션 비교 및 공원 경험 필수 동사입니다."},
            {"q": "4. 친구에게 '집에 가서 좀 쉬어'라고 말할 때 가장 자연스러운 원어민 표현은?", "opts": ["Take a rest", "Get some rest", "Do a rest", "Make a rest"], "ans": 1, "exp": "take a rest는 의사 처방 말투에 가깝고, 일상에서는 get some rest / take a break / rest up이 자연스럽습니다."},
            {"q": "5. 오픽에서 문장 끝 억양(Intonation)에 대한 임지혜 쌤의 핵심 지침은?", "opts": ["모든 문장 끝을 올려 말해야 활기차다", "콤마(,)에서는 살짝 올리고 마침표(.)는 반드시 내린다", "억양과 점수는 무관하다", "전치사 to, of를 길게 끌며 생각할 시간을 번다"], "ans": 1, "exp": "마침표를 계속 올리면 전체가 한 문장으로 들려 암기 티가 나며, 전치사를 길게 끄는 습관은 IH 달성 최대 적입니다."},
        ],
        "penalties": [
            "복붙 답변 금지: 자유시간에 공원 얘기를 했는데 뒤에 공원 콤보가 또 나오면 한쪽을 짧게 줄이거나 패러프레이징!",
            "주어 'I' 도배 금지: 동명사 주어(Hanging out..., Spending quiet time...)와 What/All I wanna do 구문 섞기",
            "명사 나열 금지: 'TV, sofa, table' 대신 'cutting-edge stuff', 'cozy atmosphere'처럼 형용사·부사 집중",
            "레벨 맞춤 분량: IH 목표자는 욕심내어 길게 늘리지 말고 유창한 5~7문장으로 감점 최소화 ('5골 넣고 10골 먹기' 방지)",
            "오프토픽 금지: 흑백요리사 줄거리 장황 설명 금지 — 질문의 본질(자유시간)에 집중",
            "마침표 내리기 & 전치사 끌지 않기: to / of / is 늘이지 말고 청크 단위로 말하기",
            "한국 고유문화 무리한 설명 금지: 학원(take a class), 동네의원(see my doctor), 코노(karaoke), 스터디카페(library)로 쉽게 전환",
        ],
    },
    ensure_ascii=False,
)


def build_sample_html(theme_key: str) -> str:
    t = THEMES[theme_key]
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t['title']} — OPIc 자유시간(Free Time) AL 발화 훈련 대시보드</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
  :root {{ {t['vars']} }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; background: var(--bg); color: var(--text);
    font-family: var(--font-body); line-height: 1.65; -webkit-font-smoothing: antialiased;
  }}
  .wrap {{ max-width: 1080px; margin: 0 auto; padding: 28px 20px 64px; }}
  header {{
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 20px;
    padding-bottom: 24px; border-bottom: 1px solid var(--border); margin-bottom: 28px;
  }}
  .kicker {{ font-size: 12px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); margin-bottom: 6px; }}
  h1 {{ margin: 0 0 8px; font-family: var(--font-head); font-size: clamp(24px, 3.6vw, 36px); font-weight: 600; letter-spacing: -0.025em; line-height: 1.22; }}
  .sub {{ margin: 0; color: var(--muted); font-size: 14.5px; }}
  .stats {{ display: flex; gap: 12px; flex-wrap: wrap; }}
  .stat {{ background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 16px; min-width: 105px; }}
  .stat-val {{ font-family: var(--font-head); font-size: 24px; font-weight: 600; color: var(--accent); line-height: 1.1; }}
  .stat-lbl {{ font-size: 12px; color: var(--muted); margin-top: 3px; }}

  .toolbar {{
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px;
    background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
    padding: 14px 18px; margin-bottom: 24px;
  }}
  .btn-group {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
  button {{
    font-family: inherit; font-size: 13px; font-weight: 600; cursor: pointer;
    border-radius: var(--btn-radius); padding: 8px 15px; border: 1px solid var(--border);
    background: var(--bg); color: var(--text); transition: all 0.15s;
  }}
  button:hover {{ border-color: var(--accent); color: var(--accent); }}
  button.primary {{ background: var(--accent); color: var(--accent-text); border-color: var(--accent); }}
  button.primary:hover {{ opacity: 0.92; color: var(--accent-text); }}
  button.active {{ background: var(--accent); color: var(--accent-text); border-color: var(--accent); }}

  .timer-box {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }}
  .timer-display {{
    font-family: 'Host Grotesk', Consolas, monospace; font-size: 22px; font-weight: 700;
    color: var(--accent); min-width: 68px; text-align: center;
  }}
  .progress-bar {{ width: 100%; height: 6px; background: var(--border); border-radius: 99px; overflow: hidden; margin-top: 8px; }}
  .progress-fill {{ height: 100%; width: 100%; background: var(--accent); transition: width 0.4s linear; }}

  .section {{ margin-bottom: 36px; }}
  .sec-head {{ display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }}
  .sec-head h2 {{ margin: 0; font-family: var(--font-head); font-size: 21px; font-weight: 600; letter-spacing: -0.015em; }}
  .sec-head span {{ font-size: 13px; color: var(--muted); }}

  .q-card {{
    background: var(--surface-2); border: 1.5px solid var(--accent); border-radius: var(--radius);
    padding: 18px 20px; margin-bottom: 16px;
  }}
  .q-badge {{
    display: inline-block; background: var(--accent); color: var(--accent-text);
    font-size: 11.5px; font-weight: 700; padding: 3px 11px; border-radius: 999px; margin-bottom: 8px;
  }}
  .q-text {{ font-size: 16px; font-weight: 600; margin: 0 0 8px; color: var(--text); }}
  .q-tip {{ font-size: 13px; color: var(--text-2); margin: 0; }}

  .chunk-card {{
    background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
    padding: 16px 18px; margin-bottom: 12px;
  }}
  .chunk-top {{ display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 8px; }}
  .chunk-lbl {{ font-size: 12px; font-weight: 700; color: var(--accent); }}
  .chunk-en {{ font-size: 15.5px; color: var(--text); margin: 0 0 8px; line-height: 1.72; }}
  .chunk-ko {{ font-size: 13.5px; color: var(--muted); margin: 0; padding-top: 8px; border-top: 1px dashed var(--border); }}
  .hide-ko .chunk-ko {{ display: none; }}

  .card-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 12px; }}
  .flip-card {{
    background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
    padding: 15px 16px; cursor: pointer; transition: transform 0.15s, border-color 0.15s;
  }}
  .flip-card:hover {{ transform: translateY(-2px); border-color: var(--accent); }}
  .flip-card.flipped {{ background: var(--surface-2); border-color: var(--accent); }}
  .fc-tag {{ font-size: 11px; font-weight: 700; color: var(--muted); text-transform: uppercase; margin-bottom: 6px; }}
  .fc-bad {{ font-size: 14px; color: var(--warn-text); font-weight: 600; text-decoration: line-through; }}
  .fc-good {{ font-size: 15px; color: var(--accent); font-weight: 700; margin-top: 8px; display: none; }}
  .fc-note {{ font-size: 12.5px; color: var(--text-2); margin-top: 6px; display: none; }}
  .flip-card.flipped .fc-good, .flip-card.flipped .fc-note {{ display: block; }}

  .pron-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 12px; margin-top: 16px; }}
  .pron-card {{
    background: var(--warn-bg); border: 1px solid var(--warn-border); border-radius: var(--radius);
    padding: 14px 16px; display: flex; justify-content: space-between; align-items: center; gap: 10px;
  }}
  .pron-word {{ font-size: 17px; font-weight: 700; color: var(--warn-text); }}
  .pron-ipa {{ font-size: 12px; color: var(--muted); font-family: Consolas, monospace; }}
  .pron-tip {{ font-size: 12.5px; color: var(--text-2); margin-top: 4px; }}

  .quiz-item {{
    background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
    padding: 16px 18px; margin-bottom: 12px;
  }}
  .quiz-q {{ font-weight: 700; font-size: 14.5px; margin-bottom: 10px; }}
  .quiz-opts {{ display: flex; flex-wrap: wrap; gap: 8px; }}
  .quiz-exp {{ margin-top: 10px; font-size: 13px; padding: 10px 12px; border-radius: 6px; display: none; }}
  .quiz-exp.show {{ display: block; }}
  .quiz-exp.ok {{ background: var(--ok-bg); color: var(--ok-text); }}
  .quiz-exp.no {{ background: var(--warn-bg); color: var(--warn-text); }}

  .pen-list {{ list-style: none; padding: 0; margin: 0; display: grid; gap: 8px; }}
  .pen-list li {{
    background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
    padding: 12px 15px; display: flex; align-items: flex-start; gap: 10px; font-size: 13.5px; color: var(--text-2);
  }}
  .pen-list input {{ margin-top: 4px; accent-color: var(--accent); transform: scale(1.15); }}

  footer {{
    margin-top: 40px; background: var(--inv-bg); color: var(--inv-text);
    border-radius: var(--radius); padding: 22px 24px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px;
    font-size: 13px;
  }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <div class="kicker">HACKERS OPIC AL · 임지혜 3월 기출유형 특강 (58:54)</div>
      <h1>OPIc '자유시간(Free Time)' AL 발화 트레이너</h1>
      <p class="sub">3단 콤보 섀도잉(TTS) · 75초/95초 실전 타이머 · 콩글리시➔AL 플래시카드 · 불규칙 과거동사 퀴즈</p>
    </div>
    <div class="stats">
      <div class="stat"><div class="stat-val">3</div><div class="stat-lbl">실전 콤보 스크립트</div></div>
      <div class="stat"><div class="stat-val">16</div><div class="stat-lbl">AL 치환 플래시카드</div></div>
      <div class="stat"><div class="stat-val">7</div><div class="stat-lbl">감점 회피 법칙</div></div>
    </div>
  </header>

  <!-- Speaking Timer & TTS Control Bar -->
  <div class="toolbar">
    <div class="timer-box">
      <strong>⏱️ 발화 타이머:</strong>
      <span class="timer-display" id="timer">01:15</span>
      <button class="primary" onclick="startTimer()">시작</button>
      <button onclick="pauseTimer()">일시정지</button>
      <button onclick="resetTimer(75)">IH 75초</button>
      <button onclick="resetTimer(95)">AL 95초</button>
    </div>
    <div class="btn-group">
      <strong>🔊 TTS 속도:</strong>
      <button id="spd-085" onclick="setRate(0.85)">0.85x</button>
      <button id="spd-100" class="active" onclick="setRate(1.0)">1.0x</button>
      <button id="spd-115" onclick="setRate(1.15)">1.15x</button>
      <button onclick="stopTTS()">⏹ 정지</button>
    </div>
    <div class="progress-bar"><div class="progress-fill" id="timer-bar"></div></div>
  </div>

  <!-- Section 1: 3-Combo Shadowing Scripts -->
  <section class="section">
    <div class="sec-head">
      <h2>1. 3단 콤보 AL 실전 스크립트 & 섀도잉</h2>
      <div class="btn-group">
        <button id="tab-q1" class="active" onclick="selectCombo('q1')">Q1. 루틴 묘사</button>
        <button id="tab-q2" onclick="selectCombo('q2')">Q2. 과거 vs 현재</button>
        <button id="tab-q3" onclick="selectCombo('q3')">Q3. 최근 경험</button>
        <button onclick="toggleKo()" id="btn-ko">한글 해석 숨기기</button>
        <button class="primary" onclick="speakCombo()">🔊 콤보 전체 듣기</button>
      </div>
    </div>
    <div id="combo-container"></div>
  </section>

  <!-- Section 2: Konglish -> AL Flashcards & 4 Deadly Pronunciations -->
  <section class="section">
    <div class="sec-head">
      <h2>2. 콩글리시 ➔ AL 업그레이드 플래시카드 (클릭해서 뒤집기)</h2>
      <div class="btn-group">
        <button onclick="flipAll(true)">전체 정답 보기</button>
        <button onclick="flipAll(false)">전체 가리기</button>
      </div>
    </div>
    <div class="card-grid" id="card-grid"></div>

    <h3 style="margin:24px 0 8px;font-size:16px;">⚠️ 원어민이 못 알아듣는 치명적 4대 발음 (클릭해 소리 듣기)</h3>
    <div class="pron-grid" id="pron-grid"></div>
  </section>

  <!-- Section 3: Irregular Past Verb & Strategy Quiz -->
  <section class="section">
    <div class="sec-head">
      <h2>3. 불규칙 과거동사 & AL 핵심 자가 점검 퀴즈</h2>
      <span id="quiz-score">0 / 5 풀이 완료</span>
    </div>
    <div id="quiz-container"></div>
  </section>

  <!-- Section 4: 7 Penalty Avoidance Checklist -->
  <section class="section">
    <div class="sec-head">
      <h2>4. IM2 늪 탈출 7대 감점 회피 체크리스트 (녹음 후 점검)</h2>
      <span>시험 전 반드시 소리 내어 녹음해 확인하세요</span>
    </div>
    <ul class="pen-list" id="pen-list"></ul>
  </section>

  <footer>
    <div><strong>MyWiki OPIc Study Trainer</strong> · 해커스 임지혜 '자유시간(Free Time)' 돌발주제 완벽 대비</div>
    <div>Theme: {t['title']}</div>
  </footer>
</div>

<script>
var DATA = {DATA_JSON};
var currentCombo = 'q1';
var ttsRate = 1.0;
var hideKo = false;
var timerTotal = 75, timerLeft = 75, timerId = null;
var quizAnswered = {{}};

function speakText(text) {{
  if (!('speechSynthesis' in window)) {{ alert('이 브라우저는 Web Speech TTS를 지원하지 않습니다.'); return; }}
  window.speechSynthesis.cancel();
  var u = new SpeechSynthesisUtterance(text);
  u.lang = 'en-US';
  u.rate = ttsRate;
  window.speechSynthesis.speak(u);
}}
function stopTTS() {{ if ('speechSynthesis' in window) window.speechSynthesis.cancel(); }}
function setRate(r) {{
  ttsRate = r;
  ['085','100','115'].forEach(function(k) {{
    document.getElementById('spd-' + k).classList.toggle('active', parseFloat(k)/100 === r);
  }});
}}
function updateTimerUI() {{
  var m = String(Math.floor(timerLeft / 60)).padStart(2, '0');
  var s = String(timerLeft % 60).padStart(2, '0');
  document.getElementById('timer').textContent = m + ':' + s;
  document.getElementById('timer-bar').style.width = ((timerLeft / timerTotal) * 100) + '%';
}}
function startTimer() {{
  if (timerId) return;
  timerId = setInterval(function() {{
    if (timerLeft > 0) {{ timerLeft--; updateTimerUI(); }}
    else {{ pauseTimer(); }}
  }}, 1000);
}}
function pauseTimer() {{ clearInterval(timerId); timerId = null; }}
function resetTimer(sec) {{ pauseTimer(); timerTotal = sec; timerLeft = sec; updateTimerUI(); }}

function selectCombo(id) {{
  currentCombo = id;
  ['q1','q2','q3'].forEach(function(k) {{
    document.getElementById('tab-' + k).classList.toggle('active', k === id);
  }});
  var c = DATA.combos.find(function(x) {{ return x.id === id; }});
  var html = '<div class="q-card">' +
    '<div class="q-badge">' + c.badge + '</div>' +
    '<p class="q-text">“' + c.question + '”</p>' +
    '<p class="q-tip">💡 ' + c.tip + '</p>' +
    '<div style="margin-top:10px;"><button onclick="speakText(DATA.combos.find(x=>x.id===currentCombo).question)">🔊 에바 질문 듣기</button></div>' +
    '</div>';
  c.chunks.forEach(function(ch, idx) {{
    html += '<div class="chunk-card">' +
      '<div class="chunk-top"><span class="chunk-lbl">' + ch.label + '</span>' +
      '<button onclick="speakChunk(' + idx + ')">🔊 문단 듣기</button></div>' +
      '<p class="chunk-en">' + ch.en + '</p>' +
      '<p class="chunk-ko">' + ch.ko + '</p></div>';
  }});
  var box = document.getElementById('combo-container');
  box.innerHTML = html;
  box.classList.toggle('hide-ko', hideKo);
}}
function speakChunk(idx) {{
  var c = DATA.combos.find(function(x) {{ return x.id === currentCombo; }});
  speakText(c.chunks[idx].en);
}}
function speakCombo() {{
  var c = DATA.combos.find(function(x) {{ return x.id === currentCombo; }});
  speakText(c.chunks.map(function(x) {{ return x.en; }}).join(' '));
}}
function toggleKo() {{
  hideKo = !hideKo;
  document.getElementById('combo-container').classList.toggle('hide-ko', hideKo);
  document.getElementById('btn-ko').textContent = hideKo ? '한글 해석 보기' : '한글 해석 숨기기';
}}

function renderCards() {{
  var g = document.getElementById('card-grid');
  g.innerHTML = DATA.cards.map(function(c, i) {{
    return '<div class="flip-card" id="fc-' + i + '" onclick="flipCard(' + i + ')">' +
      '<div class="fc-tag">Tap to Reveal AL Expression #' + (i + 1) + '</div>' +
      '<div class="fc-bad">' + c.bad + '</div>' +
      '<div class="fc-good">✅ ' + c.good + '</div>' +
      '<div class="fc-note">' + c.note + ' <button style="padding:3px 9px;font-size:11px;margin-left:6px;" onclick="event.stopPropagation();speakText(DATA.cards[' + i + '].good.split(\\'/\\')[0])">🔊</button></div>' +
      '</div>';
  }}).join('');
}}
function flipCard(i) {{ document.getElementById('fc-' + i).classList.toggle('flipped'); }}
function flipAll(open) {{
  DATA.cards.forEach(function(_, i) {{ document.getElementById('fc-' + i).classList.toggle('flipped', open); }});
}}

function renderProns() {{
  document.getElementById('pron-grid').innerHTML = DATA.pronunciations.map(function(p, i) {{
    return '<div class="pron-card"><div>' +
      '<div class="pron-word">' + p.word + ' <span class="pron-ipa">' + p.ipa + '</span></div>' +
      '<div class="pron-tip">' + p.tip + '</div></div>' +
      '<button onclick="speakText(DATA.pronunciations[' + i + '].word)">🔊</button></div>';
  }}).join('');
}}

function renderQuiz() {{
  document.getElementById('quiz-container').innerHTML = DATA.quiz.map(function(q, qi) {{
    var opts = q.opts.map(function(o, oi) {{
      return '<button onclick="answerQuiz(' + qi + ',' + oi + ')">' + o + '</button>';
    }}).join('');
    return '<div class="quiz-item"><div class="quiz-q">' + q.q + '</div>' +
      '<div class="quiz-opts">' + opts + '</div>' +
      '<div class="quiz-exp" id="qexp-' + qi + '"></div></div>';
  }}).join('');
}}
function answerQuiz(qi, oi) {{
  var q = DATA.quiz[qi];
  var ok = (oi === q.ans);
  quizAnswered[qi] = ok;
  var el = document.getElementById('qexp-' + qi);
  el.className = 'quiz-exp show ' + (ok ? 'ok' : 'no');
  el.textContent = (ok ? '✅ 정답! ' : '❌ 오답! 정답은 "' + q.opts[q.ans] + '". ') + q.exp;
  var solved = Object.keys(quizAnswered).length;
  var right = Object.values(quizAnswered).filter(Boolean).length;
  document.getElementById('quiz-score').textContent = solved + ' / ' + DATA.quiz.length + ' 풀이 (정답 ' + right + '개)';
}}

function renderPenalties() {{
  document.getElementById('pen-list').innerHTML = DATA.penalties.map(function(p, i) {{
    return '<li><input type="checkbox" id="pen-' + i + '"><label for="pen-' + i + '"><strong>#' + (i + 1) + '.</strong> ' + p + '</label></li>';
  }}).join('');
}}

selectCombo('q1');
renderCards();
renderProns();
renderQuiz();
renderPenalties();
updateTimerUI();
</script>
</body>
</html>
"""


def build_viewer() -> str:
    return """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>OPIc '자유시간' 발화 훈련 HTML 3종 비교 뷰어 — MyWiki HTML Style Picker</title>
<style>
  :root { --bg:#0f172a; --panel:#1e293b; --border:#334155; --text:#f8fafc; --muted:#94a3b8; --accent:#38bdf8; --amber:#f59e0b; }
  * { box-sizing:border-box; }
  body { margin:0; font-family:'Apple SD Gothic Neo','Malgun Gothic',sans-serif; background:var(--bg); color:var(--text); display:flex; flex-direction:column; height:100vh; }
  .topbar { background:var(--panel); border-bottom:1px solid var(--border); padding:12px 20px; display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px; }
  .brand { font-weight:800; font-size:15px; display:flex; align-items:center; gap:8px; }
  .brand span { background:#2e5bff; color:#fff; font-size:11px; padding:2px 8px; border-radius:999px; }
  .controls { display:flex; flex-wrap:wrap; align-items:center; gap:8px; }
  .btn { border:1px solid var(--border); background:#0f172a; color:var(--text); padding:8px 13px; border-radius:8px; font-size:13px; font-weight:600; cursor:pointer; }
  .btn:hover { border-color:var(--accent); color:var(--accent); }
  .btn.active { background:var(--accent); color:#0f172a; border-color:var(--accent); }
  .btn.vp.active { background:var(--amber); color:#0f172a; border-color:var(--amber); }
  .desc-bar { background:#131c2e; border-bottom:1px solid var(--border); padding:10px 20px; display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px; font-size:13px; color:var(--muted); }
  .desc-bar strong { color:#fff; }
  .ext-links { display:flex; flex-wrap:wrap; align-items:center; gap:8px; }
  .ext-links a { color:var(--accent); text-decoration:none; background:rgba(56,189,248,0.1); border:1px solid rgba(56,189,248,0.3); padding:4px 10px; border-radius:6px; font-size:12px; font-weight:600; }
  .stage { flex:1; overflow:auto; padding:20px; display:flex; justify-content:center; gap:16px; background:radial-gradient(circle at top, #1e293b 0%, #0b1120 100%); }
  .frame-wrap { display:flex; flex-direction:column; height:100%; min-height:760px; border-radius:12px; overflow:hidden; border:1px solid var(--border); background:#fff; transition:width 0.2s; }
  .frame-header { background:#1e293b; color:#e2e8f0; padding:8px 14px; font-size:12px; font-weight:700; display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--border); }
  .frame-header a { color:#38bdf8; text-decoration:none; }
  iframe { width:100%; flex:1; border:none; }
  .desktop-w { width:1120px; max-width:100%; }
  .mobile-w { width:410px; max-width:100%; }
  .grid-w { width:32.5%; min-width:360px; }
</style>
</head>
<body>
  <div class="topbar">
    <div class="brand">🎙️ OPIc '자유시간' 발화 훈련 대시보드 3종 비교 <span>해커스 임지혜 AL 특강</span></div>
    <div class="controls">
      <button class="btn active" id="tab-1" onclick="selectMode('1')">1️⃣ DesignPrompts Cobalt</button>
      <button class="btn" id="tab-2" onclick="selectMode('2')">2️⃣ Warm Study Notebook</button>
      <button class="btn" id="tab-3" onclick="selectMode('3')">3️⃣ Midnight Focus Trainer</button>
      <button class="btn" id="tab-all" onclick="selectMode('all')">⚡ 3종 나란히 비교</button>
      <span style="color:#475569;">|</span>
      <button class="btn vp active" id="vp-desktop" onclick="setViewport('desktop')">🖥️ 데스크톱</button>
      <button class="btn vp" id="vp-mobile" onclick="setViewport('mobile')">📱 모바일</button>
    </div>
  </div>
  <div class="desc-bar">
    <div id="style-desc"></div>
    <div class="ext-links">
      <span style="color:#cbd5e1;font-weight:700;font-size:12px;">🌐 직접 골라 프롬프트 복사하기:</span>
      <a href="https://www.designprompts.dev/" target="_blank">DesignPrompts.dev ↗</a>
      <a href="https://getdesign.md/" target="_blank">GetDesign.md ↗</a>
      <a href="https://uidesignprompts.com/" target="_blank">UI Design Prompts ↗</a>
    </div>
  </div>
  <div class="stage" id="stage"></div>
<script>
const SAMPLES = {
  '1': { file:'sample_1_designprompts_cobalt.html', title:'1️⃣ DesignPrompts Cobalt Editorial', desc:'<strong>1️⃣ DesignPrompts Cobalt (추천):</strong> 순백(#ffffff) + 플랫 카드(#f7f6f6) + 코발트(#2e5bff) Pill 버튼 + Host Grotesk — 독서록과 통일된 초깔끔 모던 학습 앱 스타일.' },
  '2': { file:'sample_2_warm_study_notebook.html', title:'2️⃣ Warm Study Notebook', desc:'<strong>2️⃣ Warm Study Notebook:</strong> 따뜻한 종이색(#f7f4ee) + 명조/세리프 제목 + 앰버 형광펜 — 영어 원서와 고급 단어장을 펼친 듯 눈이 편안한 스타일.' },
  '3': { file:'sample_3_midnight_focus_trainer.html', title:'3️⃣ Midnight Focus Trainer', desc:'<strong>3️⃣ Midnight Focus Trainer:</strong> 딥 다크(#0b1120) + 시안/에메랄드 포인트 — 야간에 이어폰 끼고 타이머·TTS 섀도잉에 몰입하기 좋은 다크 모드.' }
};
let mode='1', vp='desktop';
function render() {
  ['1','2','3','all'].forEach(k => document.getElementById('tab-'+k).classList.toggle('active', k===mode));
  document.getElementById('vp-desktop').classList.toggle('active', vp==='desktop');
  document.getElementById('vp-mobile').classList.toggle('active', vp==='mobile');
  const stage = document.getElementById('stage'), desc = document.getElementById('style-desc');
  if (mode==='all') {
    desc.innerHTML = '<strong>⚡ 3종 나란히 비교:</strong> 1️⃣ Cobalt · 2️⃣ Warm Notebook · 3️⃣ Midnight Focus를 동시에 비교해 보세요.';
    stage.innerHTML = ['1','2','3'].map(k => `<div class="frame-wrap grid-w"><div class="frame-header"><span>${SAMPLES[k].title}</span><a href="${SAMPLES[k].file}" target="_blank">새 탭 ↗</a></div><iframe src="${SAMPLES[k].file}"></iframe></div>`).join('');
  } else {
    const s = SAMPLES[mode];
    desc.innerHTML = s.desc;
    stage.innerHTML = `<div class="frame-wrap ${vp==='mobile'?'mobile-w':'desktop-w'}"><div class="frame-header"><span>${s.title}</span><a href="${s.file}" target="_blank">원본 새 탭 ↗</a></div><iframe src="${s.file}"></iframe></div>`;
  }
}
function selectMode(m){ mode=m; render(); }
function setViewport(v){ vp=v; if(mode==='all') mode='1'; render(); }
render();
</script>
</body>
</html>
"""


def main():
    for key, cfg in THEMES.items():
        p = OUT_DIR / cfg["file"]
        p.write_text(build_sample_html(key), encoding="utf-8")
        print(f"[OK] {p}")
    vp = OUT_DIR / "compare_opic_dashboard_styles.html"
    vp.write_text(build_viewer(), encoding="utf-8")
    print(f"[OK] {vp}")


if __name__ == "__main__":
    main()
