// Main JS for ShopVerse

document.addEventListener('DOMContentLoaded', () => {
    // Scroll handling for navbar
    const navbar = document.querySelector('nav');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.classList.add('py-2', 'shadow-xl');
            navbar.classList.remove('py-4');
        } else {
            navbar.classList.add('py-4');
            navbar.classList.remove('py-2', 'shadow-xl');
        }
    });

    // Simple Chatbot Message Simulation
    const chatInput = document.querySelector('#chat-messages + div input');
    const chatBtn = document.querySelector('#chat-messages + div button');
    const chatBox = document.querySelector('#chat-messages');

    if (chatBtn && chatInput) {
        chatBtn.addEventListener('click', () => {
            const msg = chatInput.value.trim();
            if (msg) {
                // User message
                const userDiv = document.createElement('div');
                userDiv.className = 'flex justify-end gap-2';
                userDiv.innerHTML = `
                    <div class="bg-primary text-white p-3 rounded-2xl rounded-tr-none shadow-sm text-sm">
                        ${msg}
                    </div>
                `;
                chatBox.appendChild(userDiv);
                chatInput.value = '';
                chatBox.scrollTop = chatBox.scrollHeight;

                // Simulated Bot Response
                setTimeout(() => {
                    const botDiv = document.createElement('div');
                    botDiv.className = 'flex gap-2';
                    botDiv.innerHTML = `
                        <div class="w-8 h-8 rounded-full bg-primary/10 flex items-center justify-center text-primary text-xs shrink-0"><i class="fas fa-robot"></i></div>
                        <div class="bg-white dark:bg-slate-800 p-3 rounded-2xl rounded-tl-none shadow-sm text-sm">
                            That's interesting! I'm still learning, but you can explore our latest collections in the shop section.
                        </div>
                    `;
                    chatBox.appendChild(botDiv);
                    chatBox.scrollTop = chatBox.scrollHeight;
                }, 1000);
            }
        });
        
        chatInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') chatBtn.click();
        });
    }
});
