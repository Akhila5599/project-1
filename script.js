let currentMode = 'home';
let speechQueue = [];
let currentSpeechIndex = 0;

function spawnEmoji() {
    const container = document.getElementById('emoji-container');
    const emoji = document.createElement('div');
    emoji.className = 'floating-emoji';
    emoji.style.left = Math.random() * 95 + 'vw';
    
    const sets = {
        'home': ['🔱', '💎', '✨'],
        'indian': ['🍛', '🥘', '🌿'],
        'chinese': ['🥢', '🍜', '🥟'],
        'mexican': ['🥑', '🌮', '🌯'],
        'italian': ['🍕', '🍝', '🧀'],
        'french': ['🥖', '🥪', '🥐']
    };
    
    const currentSet = sets[currentMode] || sets['home'];
    emoji.innerText = currentSet[Math.floor(Math.random() * currentSet.length)];
    container.appendChild(emoji);
    setTimeout(() => emoji.remove(), 8000);
}
setInterval(spawnEmoji, 1200);

async function updateUI(mode, title) {
    currentMode = mode;
    document.body.className = mode + '-mode';
    document.getElementById('page-title').innerHTML = title + " 🎀";
    
    const bar = document.getElementById('chatbot-panel');
    bar.style.display = (mode === 'home') ? 'flex' : 'none';

    const res = await fetch(`/api/${mode}`);
    renderGrid(await res.json());
}

const switchToIndian = () => updateUI('indian', "Indian Spice Masterclass");
const switchToChinese = () => updateUI('chinese', "Chinese Masterclass");
const switchToMexican = () => updateUI('mexican', "Mexican Masterclass");
const switchToItalian = () => updateUI('italian', "Italian Masterclass");
const switchToFrench = () => updateUI('french', "French Masterclass");

function renderGrid(items) {
    document.getElementById('recipe-grid').innerHTML = items.map(item => `
        <div class="card" onclick="getRecipe('${item.name}')">
            <h3>${item.name}</h3><p>⏱️ ${item.time}</p>
        </div>
    `).join('');
}

async function getRecipe(name) {
    const res = await fetch(`/api/search?q=${encodeURIComponent(name)}`);
    const r = await res.json();
    speechQueue = [`Emerald Chef, let's start with ${r.name}`, ...r.process, `And finally, ${r.cleanup}`];
    currentSpeechIndex = 0;
    
    const ingredientsHtml = r.ingredients.map(ing => `<li>• ${ing}</li>`).join('');

    document.getElementById('recipe-render').innerHTML = `
        <h2 style="color:var(--dark-emerald); font-family:'Pacifico'">${r.name}</h2>
        <p style="font-weight:bold; margin-bottom:5px;">🧺 Ingredients:</p>
        <ul class="ingredient-list">
            ${ingredientsHtml}
        </ul>
        <div style="text-align:left; margin-top:20px;">
            ${r.process.map((s,i) => `<p><b>${i+1}.</b> ${s}</p>`).join('')}
        </div>
        <p style="color:var(--emerald); font-weight:bold; margin-top:15px;">💡 Pro-Tip: ${r.pro_tip}</p>
    `;
    document.getElementById('recipe-modal').style.display = 'block';
}

function speak(text) {
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(text);
    utter.pitch = 1.1;
    window.speechSynthesis.speak(utter);
}

window.startLesson = () => { currentSpeechIndex = 0; speak(speechQueue[0]); };
window.nextStep = () => { if(currentSpeechIndex < speechQueue.length-1) { currentSpeechIndex++; speak(speechQueue[currentSpeechIndex]); } };
window.replayStep = () => speak(speechQueue[currentSpeechIndex]);
window.closeModal = () => { window.speechSynthesis.cancel(); document.getElementById('recipe-modal').style.display = 'none'; };

document.getElementById('chat-send').onclick = () => {
    const input = document.getElementById('chat-input');
    const display = document.getElementById('chat-display');
    if(!input.value.trim()) return;
    display.innerText = "Chef: " + input.value;
    input.value = '';
    setTimeout(() => {
        display.innerText = "Gemini: I'm your authentic, adaptive Emerald collaborator! Let's make magic! 🌈";
    }, 700);
};

updateUI('home', "Little Chef's Kitchen");