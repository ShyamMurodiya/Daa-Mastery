/* ============================================
   HOME PAGE — JavaScript
   ============================================ */

// === Typewriter effect ===
const typewriterEl = document.getElementById('typewriter');
if (typewriterEl) {
    const words = ['Exam Success', 'Deep Understanding', 'Real Projects', 'Problem Solving'];
    let wordIndex = 0;
    let charIndex = 0;
    let isDeleting = false;

    function typewrite() {
        const currentWord = words[wordIndex];
        
        if (isDeleting) {
            typewriterEl.textContent = currentWord.substring(0, charIndex - 1);
            charIndex--;
        } else {
            typewriterEl.textContent = currentWord.substring(0, charIndex + 1);
            charIndex++;
        }

        let delay = isDeleting ? 50 : 100;

        if (!isDeleting && charIndex === currentWord.length) {
            delay = 2000;
            isDeleting = true;
        } else if (isDeleting && charIndex === 0) {
            isDeleting = false;
            wordIndex = (wordIndex + 1) % words.length;
            delay = 500;
        }

        setTimeout(typewrite, delay);
    }

    setTimeout(typewrite, 1000);
}
