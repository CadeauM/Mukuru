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

    let currentUserKurus = userData.kurus;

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
        
        // Final check before sending
        if (amount > 0 && amount <= currentUserKurus) {
            currentUserKurus -= amount;
            hideModal();
            triggerSuccessToast();
            renderProfileInfo(); // Re-render to update the balance
            
            // Reset form
            recipientInput.value = '';
            amountInput.value = '';
            validateForm();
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