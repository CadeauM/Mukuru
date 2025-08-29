const userData = {
  name: "Lerato",
  balance: 2450.00, 
  kurus: 4100, 
  avatarInitial: "LE",
  phone: "082 XXX 4567"
};

const leaderboardData = [
  { rank: 1, name: "Tariro M.", kurus: 12500 },
  { rank: 2, name: "Sizwe N.", kurus: 11200 },
  { rank: 3, name: "Amina K.", kurus: 9800 },
  { rank: 4, name: "Lerato M.", kurus: 4100, isCurrentUser: true }, 
  { rank: 5, name: "David P.", kurus: 3200 },
];

const transactionsData = [
  { type: "credit", amount: 100, description: "Send Money Bonus", date: "21 Aug" },
  { type: "credit", amount: 50, description: "Referral Bonus", date: "19 Aug" },
  { type: "debit", amount: -200, description: "Voucher Redeemed", date: "18 Aug" },
];

// BADGES DATA
const badgesData = [
    { 
      id: 'fast-start', 
      name: 'Fast Start', 
      requirement: 'Send money within 24h of signup.', 
      unlocked: true, 
      icon: 'badge-fast-start.png'
    },
    { 
      id: 'referral-king', 
      name: 'Referral King', 
      requirement: 'Successfully refer 3 new friends.', 
      unlocked: true, 
      icon: 'badge-referral-king.png' 
    },
    { 
      id: 'weekly-warrior', 
      name: 'Weekly Warrior', 
      requirement: 'Send money for 3 consecutive weeks.', 
      unlocked: false, 
      icon: 'badge-weekly-warrior.png' 
    },
    { 
      id: 'high-roller', 
      name: 'High Roller', 
      requirement: 'Send over R5,000 in one transaction.', 
      unlocked: false, 
      icon: 'badge-high-roller.png'
    },
    { 
      id: 'globetrotter', 
      name: 'Globetrotter', 
      requirement: 'Send to 3 different countries.', 
      unlocked: false, 
      icon: 'badge-globetrotter.png'
    }
];

const rewardsData = [
    { 
      id: 1, 
      partner: 'Shoprite', 
      title: 'R50 Grocery Voucher', 
      kurusCost: 500, 
      icon: 'partner-shoprite.png' // Using your new PNG
    },
    { 
      id: 2, 
      partner: 'Checkers', 
      title: 'R100 Airtime Bundle', 
      kurusCost: 1000, 
      icon: 'partner-checkers.png' // Using your new PNG
    },
    { 
      id: 3, 
      partner: 'Uber', 
      title: 'R25 Ride Credit', 
      kurusCost: 300, 
      icon: 'partner-uber.png' // Using your new PNG
    },
    { 
      id: 4, 
      partner: 'Takealot', 
      title: 'Free Delivery Code', 
      kurusCost: 750, 
      icon: 'partner-takealot.png' // Using your new PNG
    },
    { 
      id: 5, 
      partner: 'Shoprite', 
      title: 'R200 Grocery Voucher', 
      kurusCost: 2000, 
      icon: 'partner-shoprite.png' // Using your new PNG
    },
    { 
      id: 6, 
      partner: 'Mukuru', 
      title: '50% Off Next Fee', 
      kurusCost: 2500, 
      icon: 'mukuru-logo.png'
    },
];