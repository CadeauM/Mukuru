document.addEventListener('DOMContentLoaded', () => {
    // DOM Selections
    const greetingEl = document.getElementById('user-greeting');
    const avatarEl = document.getElementById('user-avatar');
    const balanceEl = document.getElementById('balance-amount');
    const kurusEl = document.getElementById('kurus-amount');
    const tierNameEl = document.getElementById('tier-name');
    const tierProgressCircleEl = document.getElementById('tier-progress-circle');
    const tierInfoLevelEl = document.getElementById('tier-info-level');
    const tierInfoNextEl = document.getElementById('tier-info-next');
    const leaderboardListEl = document.getElementById('leaderboard-list');
    const activityListEl = document.getElementById('activity-list');
    const tierMedalIconEl = document.getElementById('tier-medal-icon');
    const tierInfoNameEl = document.getElementById('tier-info-name');
    const badgesShelfEl = document.getElementById('badges-shelf');

    // Utility: Animate Counter 
    const animateCounter = (el, start, end, duration, prefix = '', decimals = 0) => {
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);
            const current = progress * (end - start) + start;
            el.textContent = `${prefix}${current.toLocaleString('en-ZA', { minimumFractionDigits: decimals, maximumFractionDigits: decimals })}`;
            if (progress < 1) window.requestAnimationFrame(step);
        };
        window.requestAnimationFrame(step);
    };

    //  Render Functions
    const renderHeader = (user) => {
        greetingEl.textContent = `Hi, ${user.name} 👋`;
        avatarEl.textContent = user.avatarInitial;
    };

    const renderBalances = (user) => {
        animateCounter(balanceEl, 0, user.balance, 1500, 'R', 2);
        animateCounter(kurusEl, 0, user.kurus, 1500);
    };

    const renderTier = (userKurus) => {
        let tierName, medalIcon, progress, nextTierText;

        // TIER LOGIC: 0-2000 Bronze, 2000-5000 Silver, 5000+ Gold
        if (userKurus >= 5000) {
            tierName = 'Gold';
            medalIcon = 'gold.svg';
            progress = 100;
            nextTierText = 'Max Level Reached';
        } else if (userKurus >= 2000) {
            tierName = 'Silver';
            medalIcon = 'silver.svg';
            progress = ((userKurus - 2000) / (5000 - 2000)) * 100;
            const needed = 5000 - userKurus;
            nextTierText = `${needed.toLocaleString()} Kurus to Gold`;
        } else {
            tierName = 'Bronze';
            medalIcon = 'bronze.svg';
            progress = (userKurus / 2000) * 100;
            const needed = 2000 - userKurus;
            nextTierText = `${needed.toLocaleString()} Kurus to Silver`;
        }
        
        tierProgressCircleEl.style.setProperty('--progress', progress);
        tierMedalIconEl.src = `assets/images/${medalIcon}`;
        tierMedalIconEl.alt = `${tierName} Medal`;
        tierInfoNameEl.textContent = `${tierName} Tier`;
        tierInfoNextEl.textContent = nextTierText;
    };

    const renderLeaderboard = (leaderboard) => {
        leaderboardListEl.innerHTML = '';
        leaderboard.forEach(entry => {
            const li = document.createElement('li');
            if (entry.isCurrentUser) li.classList.add('current-user');
            li.innerHTML = `
                <span class="list__rank">${entry.rank}</span>
                <span class="list__name">${entry.name}</span>
                <span class="list__kurus">${entry.kurus.toLocaleString()} K</span>
            `;
            leaderboardListEl.appendChild(li);
        });
    };

    const renderActivity = (transactions) => {
        activityListEl.innerHTML = '';
        transactions.forEach(tx => {
            const li = document.createElement('li');
            const amountClass = tx.type === 'credit' ? 'list__kurus--credit' : 'list__kurus--debit';
            const sign = tx.type === 'credit' ? '+' : '';
            li.innerHTML = `
                <span class="list__name">${tx.description}</span>
                <span class="list__kurus ${amountClass}">${sign}${tx.amount} Kurus</span>
            `;
            activityListEl.appendChild(li);
        });
    };

    const renderBadges = (badges) => {
        badgesShelfEl.innerHTML = '';
        badges.forEach(badge => {
            const statusClass = badge.unlocked ? 'badge-item--unlocked' : 'badge-item--locked';

            const badgeDiv = document.createElement('div');
            badgeDiv.className = `badge-item ${statusClass}`;
            
            badgeDiv.innerHTML = `
                <img src="assets/images/${badge.icon}" alt="${badge.name}" class="badge-item__image">
                <p class="badge-item__name">${badge.name}</p>
                <div class="badge-item__tooltip">${badge.requirement}</div>
            `;
            badgesShelfEl.appendChild(badgeDiv);
        });
    };

    //Initialize Dashboard
    const initializeDashboard = () => {
        // Fetch user and dashboard data from backend
        fetch('http://localhost:5000/api/dashboard?username=lerato') // Replace with dynamic username if needed
          .then(res => res.json())
          .then(data => {
            // data: { user, leaderboard, transactions, badges }
            renderHeader(data.user);
            renderBalances(data.user);
            renderTier(data.user.kurus);
            renderLeaderboard(data.leaderboard);
            renderActivity(data.transactions);
            renderBadges(data.badges);
          })
          .catch(() => {
            // fallback or error handling
            renderHeader({ name: "User", avatarInitial: "U" });
            renderBalances({ balance: 0, kurus: 0 });
            renderTier(0);
            renderLeaderboard([]);
            renderActivity([]);
            renderBadges([]);
          });
    };

    initializeDashboard();
});