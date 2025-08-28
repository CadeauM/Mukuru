
---

# Shentax: MuKuru Loyalty Royalty Hub  
### Where Sending Money Feels Like Winning  
**Built for SheHacks 2025 | WeThinkCode x Mukuru**

> 💬 *"Hey, I’m Tsala — your KuruHelper! Let’s make sending money fun, one Kuru at a time."*

Welcome to **Shentax**, a gamified loyalty experience that turns every remittance into a **rewarding journey across Africa**. 🚀✈️

We didn’t just build a points system — we built a **Kuru Kingdom**, where users earn **Kurus**, unlock **badges**, climb the **leaderboard**, and redeem rewards — all while sending money home with **Mukuru**.

---

## Challenge Solved: The 4 Pillars of Loyalty

| Pillar | ✅ Implemented? | Highlights |
|-------|----------------|----------|
| **1. Send** | ✅ | Simulated remittance with currency converter |
| **2. Earn** | ✅ | Kurus awarded per R100 sent + referrals + quizzes |
| **3. Manage** | ✅ | Balance, history, tier progress |
| **4. Spend** | ✅ | Tier-based marketplace with gifting |

 **Bonus Features** (We went beyond!):
- 🏆 Tiers & Badges (Bronze → Gold)
- 📊 Leaderboard (Top 30-day earners)
- 🎮 Gamified UX: Plane animations, coin throws
- 🤖 KuruTsala Chatbot (friendly Setswana-named helper)
- 🎁 Gift Kurus as vouchers

---

##  Interactive Demo Preview

> 🔍 *Imagine tapping through our app…*

### 📱 Dashboard: Your Kuru Kingdom
```text
👤 nomsa_za
💰 Mukuru Balance: R2,450  
🟡 Kurus: 1,250  
🏅 Tier: Silver (Core) – 75% to Gold!
🚀 Last Send: +5 Kurus → "Plane flew to Zimbabwe!"

🏆 Leaderboard (Top 3):
1. tendai_zw – 1,800 Kurus
2. nomsa_za – 1,250 Kurus
3. karim_sn – 890 Kurus

👉 “Climb the ranks! Refer a friend for +10 Kurus.”
```

---

###  Send Money → Earn Kurus
```text
Enter amount (ZAR): [ R500 ▶️ SEND ]

 ANIMATION: Plane flies from SA to Malawi
🎉 +5 Kurus earned!
🟡 Kurus balance: 1,255 → Coins bounce across screen!
```

---

### 🛍️ Rewards Marketplace
| Reward | Cost | Tier |
|-------|------|------|
| R100 Spar Voucher | 500 Kurus | 🟤 Bronze |
| R200 Checkers Card | 1,800 Kurus | ⚪ Silver |
| Nike Shoes | 5,000 Kurus | 🟡 Gold |
| Digital Sticker Pack | 100 Kurus | 🟤 Bronze |

🛒 *"Add to Cart" → "Checkout with Kurus" → Voucher sent!"*  
🎁 **Gift Option**: "Send 200 Kurus to Thabo as a Checkers voucher"

---

### 🏆 Gamification & Fun
- **Tiers**:
  - Lite → Bronze badge
  - Core → Silver badge
  - Max → Gold badge
- **Achievements**:
  - `🚀 First Transfer`
  - `👥 Referred 3 Friends`
  - `🧠 Quiz Whiz`
- **Leaderboard**: Top users (last 30 days)

---

### 🤖 Meet Tsala – Your Kuru Helper!
```text
💬 (pop-up)
Hey! I’m Tsala, your KuruHelper 💛
Need help earning, spending, or sending?
Just ask me: “How do I get Gold?”
```

> ✅ Built with Python & integrated into frontend

---

## ⚙️ Tech Stack

| Layer | Technology | Why We Chose It |
|------|------------|----------------|
| **Frontend** | React, HTML, CSS, JS | Modular, dynamic UI with smooth animations |
| **Animations** | CSS + Framer Motion | Lightweight, fun, performant |
| **Backend** | Flask (Python), SQLite | Fast prototyping, clean API separation |
| **Auth** | Flask-Login | Secure session handling |
| **Currency** | exchangerate.host API | Real-time conversion (ZAR → USD, TZS, NGN, etc.) |
| **Chatbot** | Python logic + Flask route | Lightweight, responsive, culturally relevant |
| **IDE** | Viscode | Real-time collaboration |

---

## 🗂️ Project Structure

```
shentax/
├── client/           # React frontend (Dashboard, Send, Rewards)
├── server/           # Flask API + chatbot + auth
├── database/         # SQLite schema + seed data
├── README.md         # You are here!
├── .env              # API keys, config
```

---

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/shentax/mukuru-loyalty-hub.git
cd mukuru-loyalty-hub
```

### 2. Set up the database
```bash
cd server
python3 kuru_database.py
```
> Creates `mukuru.db` with sample users and rewards.

### 3. Start the backend
```bash
flask run
```
> Runs on `http://localhost:5000`

### 4. Start the frontend
```bash
cd ../client
npm start
```
> Opens at `http://localhost:3000`

---

## 🎁 Bonus Features Implemented

| ✅ Feature | Description |
|----------|-----------|
| **Gamification** | Tiers, achievement badges, progress bars |
| **Leaderboard** | Top users by Kurus (last 30 days) |
| **Referral System** | Unique code → +10 Kurus on use |
| **Quiz Bonus** | Complete quiz → +25 Kurus |
| **Gift Kurus** | Send points as vouchers to friends |
| **Tsala Chatbot** | Interactive helper with Setswana name |
| **Send Animation** | Plane flies across African map |
| **Coin Effects** | Kurus bounce and sparkle on earn |

---

## 👥 Team Shentax

| Name | Role | Contribution |
|------|------|--------------|
| **Lerato Mosia** | Fullstack | Rewards marketplace, cart logic,coordination, testing |
| **Cadeau Mundoringisa** | Frontend Lead | React components, UI/UX |
| **Sheila Kruger** | Chatbot Lead | KuruTsala logic & integration |
| **Makhutso Poto** |Project Lead | Presentation, Currency converter, integration, UI design ,Feature board|
| **Odelia Ntotela** |  UX Designer | Gamification, animations, branding |
| **Thabitha Maphalala** | Frontend Lead | React components, UI/UX |
| **Gloria Ndlovu** |Backend Lead | Flask API, SQLite, auth |

> 💡 All members contributed to coding, design, and demo.

---

## 📹 Demo Script Snippet

> **Presenter**: "Watch what happens when Nomsa sends R500 to Zimbabwe..."
>
> *(Clicks SEND)*  
> ✈️ Plane animation plays across African map  
> 🎉 "+5 Kurus!" with confetti and coin bounce  
> 💬 Tsala pops up: "Great send, Nomsa! Only 250 Kurus to Gold!"  
>
> **Presenter**: "Now she redeems a Spar voucher… and refers her cousin using her code: **NOM7X-KURU** — that’s +10 more Kurus!"

---

## 🏆 Why Judges Will Love This

- ✅ **Meets all core requirements** with flair
- ✅ **Creative UX**: Animations, Tsala, gamified journey
- ✅ **Technical separation**: Clean Flask API + React frontend
- ✅ **Bonus features done right**: Not just checkboxes — they’re *fun*
- ✅ **Mukuru-aligned**: African-centered, brand-consistent, empowering

---

## 🙌 Thank You!

Built with ❤️ by Team **Shentax** at **SheHacks 2025**  
For Mukuru — *because sending money should feel good.*

> 💬 Final words from Tsala:  
> *"You’ve got this. Send. Earn. Shine. I’m proud of you, Tsala."*

---

Let me know if you'd like:
- A **GitHub Pages** version of this README
- A **presentation slide deck** to match
- To add **screenshots** or **video demo link**
- A **contributor emoji key** (💻 = code, 🎨 = design, etc.)

You're ready to win! 🏆🚀🇿🇦
