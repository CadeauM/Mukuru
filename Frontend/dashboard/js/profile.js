document.addEventListener('DOMContentLoaded', () => {
    // --- DOM Selections ---
    const profileAvatarEl = document.getElementById('profile-avatar');
    const profileNameEl = document.getElementById('profile-name');
    const profilePhoneEl = document.getElementById('profile-phone');
    const userKurusBalanceEl = document.getElementById('user-kurus-balance');
    const recipientInput = document.getElementById('recipient-number');
    const amountInput = document.getElementById('kurus-amount');
    const sendBtn = document.getElementById('send-kurus-btn');
    const sendForm = document.getElementById('send-kurus-form');
    
    // Modal Selections
    const modal = document.getElementById('send-kurus-modal');
    const modalDetails = document.getElementById('send-kurus-modal-details');
    const confirmSendBtn = document.getElementById('confirm-send-btn');
    const cancelSendBtn = document.getElementById('cancel-send-btn');
    const animationContainer = document.getElementById('animation-container');

    let currentUserKurus = 0;
    let userData = {};

    // Fetch user profile from backend
    fetch('http://localhost:5000/api/user/lerato') // Replace with dynamic username
      .then(res => res.json())
      .then(user => {
        userData = user;
        currentUserKurus = user.kurus_balance;
        renderProfileInfo();
      });

    // --- Core Functions ---
    const renderProfileInfo = () => {
        profileAvatarEl.textContent = userData.avatarInitial;
        profileNameEl.textContent = userData.name;
        profilePhoneEl.textContent = userData.phone;
        userKurusBalanceEl.textContent = currentUserKurus.toLocaleString();
    };

    const validateForm = () => {
        const recipient = recipientInput.value.trim();
        const amount = parseInt(amountInput.value);
        const hasEnoughKurus = amount <= currentUserKurus;

        if (recipient.length > 5 && amount > 0 && hasEnoughKurus) {
            sendBtn.disabled = false;
        } else {
            sendBtn.disabled = true;
        }
    };

    const showModal = (recipient, amount) => {
        modalDetails.innerHTML = `You are about to send <strong>${amount.toLocaleString()} Kurus</strong> to <strong>${recipient}</strong>.`;
        modal.classList.remove('hidden');
    };

    const hideModal = () => {
        modal.classList.add('hidden');
    };

    const handleSendKurus = () => {
        const amount = parseInt(amountInput.value);
        const recipient = recipientInput.value.trim();

        if (amount > 0 && amount <= currentUserKurus) {
            // POST to backend to send Kurus
            fetch('http://localhost:5000/api/send_kurus', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ sender: userData.username, recipient, amount })
            })
            .then(res => res.json())
            .then(result => {
                if (result.success) {
                    currentUserKurus -= amount;
                    hideModal();
                    triggerSuccessToast();
                    renderProfileInfo();
                    recipientInput.value = '';
                    amountInput.value = '';
                    validateForm();
                } else {
                    alert(result.error || "Something went wrong. Please check your balance and try again.");
                    hideModal();
                }
            });
        } else {
            alert("Something went wrong. Please check your balance and try again.");
            hideModal();
        }
    };

    const triggerSuccessToast = () => {
        const toast = document.createElement('div');
        toast.className = 'toast';
        toast.innerHTML = '✅ Kurus Sent Successfully!';
        animationContainer.appendChild(toast);
        setTimeout(() => toast.remove(), 3000);
    };

    // --- Event Listeners ---
    [recipientInput, amountInput].forEach(input => {
        input.addEventListener('input', validateForm);
    });

    sendForm.addEventListener('submit', (e) => {
        e.preventDefault(); 
        const recipient = recipientInput.value.trim();
        const amount = parseInt(amountInput.value);
        showModal(recipient, amount);
    });
    
    confirmSendBtn.addEventListener('click', handleSendKurus);
    cancelSendBtn.addEventListener('click', hideModal);
    modal.addEventListener('click', (e) => {
        if (e.target === modal) hideModal();
    });

    // --- Initial Page Load ---
    renderProfileInfo();
});