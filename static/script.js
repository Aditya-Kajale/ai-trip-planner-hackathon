// script.js
document.addEventListener('DOMContentLoaded', () => {
    // --- State and Initializations ---
    let totalCost = 0;
    let costItems = []; 
    let chatHistory = [];
    const chatContainer = document.getElementById('chat-container');
    const chatForm = document.getElementById('chat-form');
    const chatInput = document.getElementById('chat-input');
    const totalCostEl = document.getElementById('total-cost');
    const costBreakdownList = document.getElementById('cost-breakdown-list'); 
    const mapContainer = document.getElementById('mapid');
    const checkoutBtn = document.getElementById('checkout-btn');
    
    // Selectors for user profile
    const userCardToggle = document.getElementById('user-card-toggle');
    const userProfileDetails = document.querySelector('.user-profile-details');
    const userAvatar = document.querySelector('.user-avatar');
    const userName = document.querySelector('.user-name');
    const personaBadge = document.querySelector('.persona-badge span:nth-child(2)');
    const personaEmoji = document.querySelector('.persona-badge span:nth-child(1)');
    const personaDescription = document.querySelector('.persona-description');
    const userEmail = document.querySelector('.user-email');

    // NEW: Define different user personas
    const personas = [
        {
            name: "Rajiv Mehra",
            email: "rajiv.mehra@example.com",
            avatar: "https://i.pravatar.cc/150?u=a042581f4e29026704a",
            persona: "Adventure Seeker",
            emoji: "⛰️",
            description: "Loves trekking, paragliding, and river rafting. Always looking for the next thrill. Budget-conscious but will splurge on unique experiences."
        },
        {
            name: "Priya Sharma",
            email: "priya.sharma@example.com",
            avatar: "https://i.pravatar.cc/150?u=a042581f4e29026704d",
            persona: "Culture Vulture",
            emoji: "🏛️",
            description: "Immersive and historical. Passionate about museums, historical sites, and local cooking classes. Values educational experiences."
        },
        {
            name: "Aisha Khan",
            email: "aisha.khan@example.com",
            avatar: "https://i.pravatar.cc/150?u=a042581f4e29026704b",
            persona: "Relaxation Enthusiast",
            emoji: "🧘‍♀️",
            description: "Prefers quiet beaches, spa resorts, and leisurely strolls. Focuses on comfort and unwinding. Willing to pay more for luxury and serenity."
        },
        {
            name: "Vikram Singh",
            email: "vikram.singh@example.com",
            avatar: "https://i.pravatar.cc/150?u=a042581f4e29026704c",
            persona: "Foodie Traveler",
            emoji: "🍽️",
            description: "Travels primarily to taste new cuisines. Seeks out local markets, street food tours, and top-rated restaurants. Food is the priority."
        }
    ];

    // NEW: Function to select and display a random persona
    function selectRandomPersona() {
        const randomPersona = personas[Math.floor(Math.random() * personas.length)];
        userAvatar.src = randomPersona.avatar;
        userAvatar.alt = randomPersona.name;
        userName.textContent = randomPersona.name;
        userEmail.textContent = randomPersona.email;
        personaBadge.textContent = randomPersona.persona;
        personaEmoji.textContent = randomPersona.emoji;
        personaDescription.textContent = randomPersona.description;
    }

    // NEW: Call the function to set an initial random persona on page load
    selectRandomPersona();

    // Initially collapse the user profile
    userProfileDetails.classList.add('collapsed');
    userCardToggle.setAttribute('aria-expanded', 'false');
    userCardToggle.querySelector('svg').style.transform = 'rotate(0deg)'; // Arrow points down when collapsed

    // Selector for quick-entry buttons
    const quickButtonsContainer = document.getElementById('quick-buttons-container');
    const weatherContainer = document.getElementById('weather-forecast-container');

    // Initialize Leaflet Map
    const mymap = L.map(mapContainer).setView([20.5937, 78.9629], 5);
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; OpenStreetMap contributors'
    }).addTo(mymap);
    const marker = L.marker([20.5937, 78.9629], { opacity: 0 }).addTo(mymap);

    setTimeout(() => mymap.invalidateSize(), 100);

    // MODIFIED: Create a new geocoder instance and store it
    const geocoder = L.Control.geocoder({
        defaultMarkGeocodedLocation: false,
        placeholder: "Search for a location..."
    });

    // MODIFIED: Event listener for the geocoder to handle search results
    geocoder.on('markgeocode', function(e) {
        const bbox = e.geocode.bbox;
        const poly = L.polygon([
            bbox.getSouthEast(),
            bbox.getNorthEast(),
            bbox.getNorthWest(),
            bbox.getSouthWest()
        ]).addTo(mymap);
        mymap.fitBounds(poly.getBounds());
    });

    // MODIFIED: Add the geocoder to the map, then move its container to the desired div
    geocoder.addTo(mymap);
    document.getElementById('map-search-container').appendChild(geocoder.getContainer());
    
    // Hardcoded coordinates for AI responses
    const locationCoordinates = {
        "goa": [15.2993, 74.1240], "mumbai": [19.0760, 72.8777], "jaipur": [26.9124, 75.7873],
        "udaipur": [24.5854, 73.7125], "kerala": [10.8505, 76.2711], "new delhi": [28.7041, 77.1025]
    };

    // --- Core Functions ---
    // Update the map for AI responses using the hardcoded list
    function updateMap(locationName) {
        const location = locationName.toLowerCase().split(',')[0].trim();
        const coords = locationCoordinates[location];
        if (coords) {
            mymap.flyTo(coords, 10);
            marker.setLatLng(coords).setOpacity(1);
        }
    }

    // NEW: Function to render the cost breakdown list
    function renderCostBreakdown() {
        if (costItems.length === 0) {
            costBreakdownList.innerHTML = '<p class="placeholder-text">Add your first item to see the breakdown.</p>';
        } else {
            costBreakdownList.innerHTML = '';
            costItems.forEach(item => {
                const itemEl = document.createElement('div');
                itemEl.classList.add('breakdown-item');
                itemEl.innerHTML = `
                    <span class="item-name">${item.name}</span>
                    <span class="item-price">₹${item.price.toLocaleString()}</span>
                `;
                costBreakdownList.appendChild(itemEl);
            });
        }
    }

    // MODIFIED: Update total cost and check if checkout button should be enabled
    function updateTotalCost(price, name) {
        totalCost += parseFloat(price);
        costItems.push({ name: name, price: parseFloat(price) }); // NEW: Add item to the array
        totalCostEl.textContent = `₹${totalCost.toLocaleString()}`;
        renderCostBreakdown(); // NEW: Call the render function
        if (totalCost > 0) {
            checkoutBtn.disabled = false;
            checkoutBtn.style.backgroundColor = 'var(--primary-blue)';
            checkoutBtn.style.color = 'white';
        }
    }

    function createBubble(content, type) {
        const bubble = document.createElement('div');
        bubble.classList.add('chat-bubble', type === 'user' ? 'user-bubble' : 'ai-bubble');
        bubble.innerHTML = content;
        chatContainer.prepend(bubble);
        chatContainer.scrollTop = 0;
        return bubble;
    }

    function showWeatherCard() {
        weatherContainer.style.display = 'block';
    }

    function hideWeatherCard() {
        weatherContainer.style.display = 'block' ;
    }

    function parseAndRender(fullResponse, targetBubble) {
        const jsonRegex = /```json\n(\{[\s\S]*?\})\n```/g;
        let textPart = fullResponse.replace(jsonRegex, '').trim();
        let renderedHtml = marked.parse(textPart);

        const jsonMatches = [...fullResponse.matchAll(jsonRegex)];
        jsonMatches.forEach(match => {
            const jsonStr = match[1];
            try {
                const data = JSON.parse(jsonStr);
                if (data.location) {
                    updateMap(data.location);
                    showWeatherCard();
                }
                if (data.price) updateTotalCost(data.price, data.name);
                
                const priceText = data.price ? `₹${parseFloat(data.price).toLocaleString()}` : 'N/A';
                renderedHtml += `
                    <div class="structured-card">
                        <img src="${data.type === 'stay' ? 'https://i.imgur.com/J84hUfA.png' : data.type === 'activity' ? 'https://i.imgur.com/N5e2d6V.png' : 'https://i.imgur.com/pCKlH0a.png'}" alt="${data.type}">
                        <div class="flex-grow">
                            <h4>${data.name}</h4>
                            <p><strong>Location:</strong> ${data.location || 'N/A'}</p>
                            <p class="cost-display">${priceText}</p>
                        </div>
                    </div>
                `;
            } catch (e) {
                console.error("Failed to parse JSON:", e);
            }
        });

        targetBubble.innerHTML = renderedHtml;
        chatContainer.scrollTop = 0;
    }

    // --- Event Listeners ---
    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const prompt = chatInput.value.trim();
        if (!prompt) return;

        // NEW: Hide the quick buttons after the first message is sent
        if (quickButtonsContainer) {
            quickButtonsContainer.style.display = 'none';
        }

        createBubble(prompt, 'user');
        chatHistory.push({ role: 'user', content: prompt });
        chatInput.value = '';
        const aiBubble = createBubble('Thinking<span class="loading-dot">.</span><span class="loading-dot">.</span><span class="loading-dot">.</span>', 'ai');
        try {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prompt, history: chatHistory })
            });
            if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
            const reader = response.body.getReader();
            const decoder = new TextDecoder();
            let accumulatedText = '';
            while (true) {
                const { done, value } = await reader.read();
                if (done) break;
                accumulatedText += decoder.decode(value, { stream: true });
                aiBubble.innerHTML = marked.parse(accumulatedText + ' ▌');
            }
            const fullResponse = accumulatedText;
            parseAndRender(fullResponse, aiBubble);
            chatHistory.push({ role: 'assistant', content: fullResponse });
        } catch (error) {
            aiBubble.innerHTML = "Sorry, I couldn't connect to the planning service. Please check the console for details.";
            console.error("Chat request failed:", error);
        }
    });

    // Event listener for collapsing the user card details
    userCardToggle.addEventListener('click', () => {
        const isCollapsed = userProfileDetails.classList.toggle('collapsed');
        userCardToggle.setAttribute('aria-expanded', !isCollapsed);
        const svg = userCardToggle.querySelector('svg');
        // Correct the logic: Rotate the chevron when the panel is NOT collapsed
        svg.style.transform = isCollapsed ? 'rotate(0deg)' : 'rotate(180deg)';
    });

    window.addEventListener('resize', () => {
        mymap.invalidateSize();
    });

    const cities = [
        { prompt: "Plan a trip to Goa 🏖️", emoji: "🏖️" },
        { prompt: "Explore the Pink City 💖", emoji: "🏰" },
        { prompt: "Find adventures in Mumbai 🌃", emoji: "🌃" },
        { prompt: "Discover Kerala's backwaters 🛶", emoji: "🛶" },
        { prompt: "Explore historical New Delhi 🏛️", emoji: "🏛️" },
        { prompt: "Discover the City of Lakes 🏰", emoji: "🏰" },
        { prompt: "Experience Kochi's culture ⛵", emoji: "⛵" },
        { prompt: "Witness the Ganga Aarti 🙏", emoji: "🌅" }
    ];

    function getRandomCities(arr, num) {
        const shuffled = [...arr].sort(() => 0.5 - Math.random());
        return shuffled.slice(0, num);
    }

    function createQuickButtons() {
        // Clear existing buttons
        quickButtonsContainer.innerHTML = '';
        
        const randomCities = getRandomCities(cities, 3);
        
        randomCities.forEach(city => {
            const button = document.createElement('button');
            button.classList.add('quick-prompt-btn');
            button.setAttribute('data-prompt', city.prompt); // Store the full prompt here
            button.innerHTML = city.prompt; // Display the full prompt with emoji
            quickButtonsContainer.appendChild(button);
            
            // Add click event listener to the new button
            button.addEventListener('click', () => {
                chatInput.value = button.getAttribute('data-prompt'); // Get the full prompt from data-prompt
                chatForm.dispatchEvent(new Event('submit'));
                quickButtonsContainer.style.display = 'none'; // Hide buttons on click
            });
        });
    }

    // Call this function at the start to create the initial random buttons
    createQuickButtons();

    // NEW: Event listener for the checkout button
    checkoutBtn.addEventListener('click', () => {
        if (totalCost > 0) {
            alert(`Proceeding to payment for a total of ₹${totalCost.toLocaleString()}.`);
            // Here you would integrate with a payment gateway service
        } else {
            alert('Please add some items to your trip before proceeding to payment.');
        }
    });

    // NEW: Initial call to render the empty cost breakdown list
    renderCostBreakdown();
    hideWeatherCard();
});