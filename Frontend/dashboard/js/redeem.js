document.addEventListener('DOMContentLoaded', () => {
    // --- DOM Selections ---
    const userKurusBalanceEl = document.getElementById('user-kurus-balance');
    const rewardsGridEl = document.getElementById('rewards-grid');
    const modalOverlayEl = document.getElementById('modal-overlay');
    const modalDetailsEl = document.getElementById('modal-reward-details');
    const confirmBtn = document.getElementById('confirm-btn');
    const cancelBtn = document.getElementById('cancel-btn');
    const animationContainer = document.getElementById('animation-container');

    let currentUserKurus = 0;
    let selectedReward = null;
    let rewardsData = [];

    // Fetch user balance and rewards from backend
    fetch('http://localhost:5000/api/user/lerato') // Replace with dynamic username
      .then(res => res.json())
      .then(user => {
        currentUserKurus = user.kurus_balance;
        renderKurusBalance();
      });

    fetch('http://localhost:5000/api/rewards')
      .then(res => res.json())
      .then(rewards => {
        rewardsData = rewards;
        renderRewards();
      });

    const renderKurusBalance = () => {
        userKurusBalanceEl.textContent = currentUserKurus.toLocaleString();
    };

    const renderRewards = () => {
        rewardsGridEl.innerHTML = '';
        rewardsData.forEach(reward => {
            const canAfford = currentUserKurus >= reward.kurusCost;
            const disabledClass = canAfford ? '' : 'reward-card--disabled';

            const rewardCard = document.createElement('div');
            rewardCard.className = `reward-card ${disabledClass}`;
            rewardCard.setAttribute('data-id', reward.id);

            rewardCard.innerHTML = `
                <div class="reward-card__icon">
                    <img src="assets/images/${reward.icon}" alt="${reward.partner}">
                </div>
                <h3 class="reward-card__title">${reward.title}</h3>
                <p class="reward-card__cost">${reward.kurusCost.toLocaleString()} Kurus</p>
            `;
            rewardsGridEl.appendChild(rewardCard);
        });
    };

    const showModal = (reward) => {
        selectedReward = reward;
        modalDetailsEl.innerHTML = `You are about to redeem <strong>${reward.title}</strong> for <strong>${reward.kurusCost.toLocaleString()} Kurus</strong>.`;
        modalOverlayEl.classList.remove('hidden');
    };

    const hideModal = () => {
        modalOverlayEl.classList.add('hidden');
        selectedReward = null;
    };

    const handleRedemption = () => {
        if (!selectedReward) return;

        // POST to backend to redeem reward
        fetch('http://localhost:5000/api/redeem', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username: 'lerato', reward_id: selectedReward.id }) // Replace with dynamic username
        })
        .then(res => res.json())
        .then(result => {
            if (result.success) {
                currentUserKurus -= selectedReward.kurusCost;
                hideModal();
                triggerSuccessAnimation();
                renderKurusBalance();
                renderRewards();
            } else {
                alert(result.error || 'Redemption failed');
            }
        });
    };

    const triggerSuccessAnimation = () => {
        const toast = document.createElement('div');
        toast.className = 'toast';
        toast.innerHTML = '✅ Redemption Successful!';
        animationContainer.appendChild(toast);
        setTimeout(() => toast.remove(), 3000);
    };


    rewardsGridEl.addEventListener('click', (e) => {
        const card = e.target.closest('.reward-card');
        if (card && !card.classList.contains('reward-card--disabled')) {
            const rewardId = parseInt(card.getAttribute('data-id'));
            const reward = rewardsData.find(r => r.id === rewardId);
            if (reward) showModal(reward);
        }
    });

    confirmBtn.addEventListener('click', handleRedemption);
    cancelBtn.addEventListener('click', hideModal);
    modalOverlayEl.addEventListener('click', (e) => {
        if (e.target === modalOverlayEl) hideModal();
    });

    // --- Initial Page Load ---
    renderKurusBalance();
    renderRewards();
});