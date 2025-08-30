document.addEventListener('DOMContentLoaded', () => {
    const destinations = [
        { id: 'ao', name: 'Angola', flag: 'flag-ao.png' },
        { id: 'bd', name: 'Bangladesh', flag: 'flag-bd.png' },
        { id: 'bw', name: 'Botswana', flag: 'flag-bw.png' },
        { id: 'bi', name: 'Burundi', flag: 'flag-bi.png' },
        { id: 'cm', name: 'Cameroon', flag: 'flag-cm.png' },
        { id: 'cn', name: 'China', flag: 'flag-cn.png' },
        { id: 'ci', name: 'Côte d’Ivoire', flag: 'flag-ci.png' },
        { id: 'cd', name: 'DRC', flag: 'flag-cd.png' },
        { id: 'et', name: 'Ethiopia', flag: 'flag-et.png' },
        { id: 'eu', name: 'European Union', flag: 'flag-eu.png' },
        { id: 'gh', name: 'Ghana', flag: 'flag-gh.png' },
        { id: 'in', name: 'India', flag: 'flag-in.png' },
        { id: 'ke', name: 'Kenya', flag: 'flag-ke.png' },
        { id: 'ls', name: 'Lesotho', flag: 'flag-ls.png' },
        { id: 'mw', name: 'Malawi', flag: 'flag-mw.png' },
        { id: 'mz', name: 'Mozambique', flag: 'flag-mz.png' },
        { id: 'ng', name: 'Nigeria', flag: 'flag-ng.png' },
        { id: 'pk', name: 'Pakistan', flag: 'flag-pk.png' },
        { id: 'rw', name: 'Rwanda', flag: 'flag-rw.png' },
        { id: 'so', name: 'Somalia', flag: 'flag-so.png' },
        { id: 'za', name: 'South Africa', flag: 'flag-za.png' },
        { id: 'tz', name: 'Tanzania', flag: 'flag-tz.png' },
        { id: 'ug', name: 'Uganda', flag: 'flag-ug.png' },
        { id: 'gb', name: 'United Kingdom', flag: 'flag-gb.png' },
        { id: 'us', name: 'USA', flag: 'flag-us.png' },
        { id: 'zm', name: 'Zambia', flag: 'flag-zm.png' },
        { id: 'zw', name: 'Zimbabwe', flag: 'flag-zw.png' }
    ];

    // DOM Selections
    const plane = document.getElementById('plane');
    const flagGrid = document.getElementById('flag-grid');
    const sendMoneyBtn = document.getElementById('send-money-btn');
    const animationContainer = document.getElementById('animation-container');
    const mainContent = document.querySelector('.earn-page');

    let currentDestinationElement = null;
    let isAnimating = false;

    // Core Functions

    const renderFlags = () => {
        destinations.forEach(dest => {
            const flagItem = document.createElement('div');
            flagItem.className = 'flag-item';
            flagItem.setAttribute('data-country-id', dest.id);
            flagItem.innerHTML = `
                <img src="assets/images/${dest.flag}" alt="${dest.name}" class="flag-item__image">
                <p class="flag-item__name">${dest.name}</p>
            `;
            flagGrid.appendChild(flagItem);
        });
    };

    // Flying plane
    const flyPlane = (destinationElement) => {
        if (!destinationElement || isAnimating) return;
        isAnimating = true;

        const mainRect = mainContent.getBoundingClientRect();
        const destRect = destinationElement.getBoundingClientRect();

        const startRect = sendMoneyBtn.getBoundingClientRect();
        const startX = (startRect.left - mainRect.left) + (startRect.width / 2);
        const startY = (startRect.top - mainRect.top) + (startRect.height / 2);

        const destX = (destRect.left - mainRect.left) + (destRect.width / 2);
        const destY = (destRect.top - mainRect.top) + (destRect.height / 2);

        const angle = Math.atan2(destY - startY, destX - startX) * (180 / Math.PI);
        
        plane.style.left = `${startX}px`;
        plane.style.top = `${startY}px`;
        plane.style.opacity = '1';
        plane.style.transition = 'transform 1.5s cubic-bezier(0.42, 0, 0.58, 1)';
        plane.style.transform = `translate(${destX - startX}px, ${destY - startY}px) rotate(${angle + 90}deg)`;

        setTimeout(() => {
            triggerSuccessAnimation();
            setTimeout(() => {
                plane.style.transition = 'none';
                plane.style.transform = 'translate(0, 0) rotate(0deg)';
                plane.style.opacity = '0';
                isAnimating = false;
            }, 1000);
        }, 1500);
    };
    
    // success animations
    const triggerSuccessAnimation = () => {
        const toast = document.createElement('div');
        toast.className = 'toast';
        toast.innerHTML = '🎉 +5 Kurus earned!';
        animationContainer.appendChild(toast);
        setTimeout(() => toast.remove(), 3000);

        for (let i = 0; i < 15; i++) {
            const coin = document.createElement('img');
            coin.src = 'assets/images/mukuru-coin.png'; 
            coin.className = 'coin';
            coin.style.top = '-50px';
            coin.style.left = `${Math.random() * 100}vw`;
            coin.style.animationDelay = `${Math.random() * 0.8}s`;
            animationContainer.appendChild(coin);
            setTimeout(() => coin.remove(), 2500);
        }
    };

    // Initialize Page
    renderFlags();

    const allFlagItems = document.querySelectorAll('.flag-item');
    allFlagItems.forEach(flag => {
        flag.addEventListener('click', () => {
            if (isAnimating) return;

            allFlagItems.forEach(item => item.classList.remove('active'));
            
            flag.classList.add('active');
            currentDestinationElement = flag;
            const countryName = flag.querySelector('.flag-item__name').textContent;
            
            sendMoneyBtn.textContent = `Send to ${countryName} & Earn`;
            sendMoneyBtn.disabled = false;
        });
    });

    sendMoneyBtn.addEventListener('click', () => {
        flyPlane(currentDestinationElement);

        // Get selected country
        const countryId = currentDestinationElement.getAttribute('data-country-id');
        const country = destinations.find(d => d.id === countryId);

        // POST to backend to record earning Kurus
        fetch('http://localhost:5000/api/earn', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username: 'lerato', country: country.name }) // Replace with dynamic username
        })
        .then(res => res.json())
        .then(result => {
            // Optionally update UI with new balance, etc.
        });
    });
});