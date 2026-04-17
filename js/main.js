/* ============================================
   DAA MASTERY HUB — Main JavaScript
   ============================================ */

// === Navbar scroll effect ===
const navbar = document.getElementById('navbar');
if (navbar) {
    window.addEventListener('scroll', () => {
        navbar.classList.toggle('scrolled', window.scrollY > 50);
    });
}

// === Mobile nav toggle ===
const navToggle = document.getElementById('navToggle');
const navLinks = document.getElementById('navLinks');
if (navToggle && navLinks) {
    navToggle.addEventListener('click', () => {
        navLinks.classList.toggle('active');
        navToggle.classList.toggle('active');
    });

    // Close on link click
    navLinks.querySelectorAll('a').forEach(link => {
        link.addEventListener('click', () => {
            navLinks.classList.remove('active');
            navToggle.classList.remove('active');
        });
    });
}

// === Set active nav link ===
function setActiveNav() {
    const currentPage = window.location.pathname.split('/').pop() || 'index.html';
    document.querySelectorAll('.nav-links a').forEach(link => {
        const linkPage = link.getAttribute('href')?.split('/').pop();
        link.classList.toggle('active', linkPage === currentPage);
    });
}
setActiveNav();

// === Smooth scroll for # links ===
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            e.preventDefault();
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    });
});

// === Intersection Observer for animations ===
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('animate-in');
            observer.unobserve(entry.target);
        }
    });
}, observerOptions);

document.querySelectorAll('.concept-section, .info-box, .unit-card, .feature-card').forEach(el => {
    observer.observe(el);
});

// === Code copy buttons ===
document.querySelectorAll('.code-copy').forEach(btn => {
    btn.addEventListener('click', () => {
        const codeBlock = btn.closest('.code-block');
        const code = codeBlock.querySelector('pre').textContent;
        navigator.clipboard.writeText(code).then(() => {
            btn.textContent = '✓ Copied!';
            setTimeout(() => { btn.textContent = 'Copy'; }, 2000);
        });
    });
});

// === Tab system ===
document.querySelectorAll('.tabs').forEach(tabContainer => {
    const buttons = tabContainer.querySelectorAll('.tab-btn');
    const parent = tabContainer.parentElement;
    const contents = parent.querySelectorAll('.tab-content');

    buttons.forEach(btn => {
        btn.addEventListener('click', () => {
            const target = btn.dataset.tab;
            buttons.forEach(b => b.classList.remove('active'));
            contents.forEach(c => c.classList.remove('active'));
            btn.classList.add('active');
            const targetContent = parent.querySelector(`[data-tab-content="${target}"]`);
            if (targetContent) targetContent.classList.add('active');
        });
    });
});

// === Quiz system ===
document.querySelectorAll('.quiz-container').forEach(quiz => {
    const options = quiz.querySelectorAll('.quiz-option');
    const explanation = quiz.querySelector('.quiz-explanation');
    let answered = false;

    options.forEach(option => {
        option.addEventListener('click', () => {
            if (answered) return;
            answered = true;

            const isCorrect = option.dataset.correct === 'true';
            option.classList.add(isCorrect ? 'correct' : 'incorrect');

            // Reveal correct answer
            if (!isCorrect) {
                options.forEach(opt => {
                    if (opt.dataset.correct === 'true') opt.classList.add('correct');
                });
            }

            // Show explanation
            if (explanation) {
                explanation.classList.add('show');
            }
        });
    });
});

// === Counter animation ===
function animateCounter(el, target) {
    let current = 0;
    const increment = target / 40;
    const timer = setInterval(() => {
        current += increment;
        if (current >= target) {
            el.textContent = target;
            clearInterval(timer);
        } else {
            el.textContent = Math.floor(current);
        }
    }, 40);
}

// Observe stat numbers
document.querySelectorAll('.stat-number').forEach(el => {
    const target = parseInt(el.dataset.target);
    const statObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                animateCounter(el, target);
                statObserver.unobserve(el);
            }
        });
    }, { threshold: 0.5 });
    statObserver.observe(el);
});

// === Utility: Scroll to top ===
function scrollToTop() {
    window.scrollTo({ top: 0, behavior: 'smooth' });
}
