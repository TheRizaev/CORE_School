// --- Логика Прелоадера ---
// Сразу блокируем скролл, чтобы пользователь не укрутил страницу вниз во время экрана загрузки
document.body.classList.add('no-scroll');

window.addEventListener('load', () => {
    const preloader = document.getElementById('preloader');
    
    // Устанавливаем минимальное время отображения прелоадера (1.2 секунды = 1200 мс)
    // Это гарантирует, что зритель успеет прочитать слово CORE
    setTimeout(() => {
        // Запускаем плавное затухание черного экрана
        preloader.classList.add('fade-out');
        
        // Возвращаем возможность скроллить сайт
        document.body.classList.remove('no-scroll');
        
        // Удаляем сам код прелоадера из браузера, чтобы он не мешал кликать на кнопки
        setTimeout(() => {
            preloader.remove();
        }, 800); // 800мс - это время, совпадающее с transition в CSS
        
    }, 1200); 
});

// Эффект появления прозрачного фона у Header при скролле вниз
const header = document.getElementById('header');

window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
        header.classList.add('scrolled');
    } else {
        header.classList.remove('scrolled');
    }
});


// Логика анимации кнопки мобильного меню (бургер)
const mobileBtn = document.getElementById('mobile-btn');

if (mobileBtn) {
    mobileBtn.addEventListener('click', () => {
        mobileBtn.classList.toggle('active');
        
        const spans = mobileBtn.querySelectorAll('span');
        
        // Превращаем три полоски в крестик
        if (mobileBtn.classList.contains('active')) {
            spans[0].style.transform = 'rotate(45deg) translate(6px, 6px)';
            spans[1].style.opacity = '0';
            spans[2].style.transform = 'rotate(-45deg) translate(6px, -6px)';
        } else {
            // Возвращаем в исходное состояние
            spans[0].style.transform = 'none';
            spans[1].style.opacity = '1';
            spans[2].style.transform = 'none';
        }
    });
}

// --- Анимация появления элементов при скролле ---
// Создаем наблюдатель
const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
        // Если элемент появился в зоне видимости экрана
        if (entry.isIntersecting) {
            entry.target.classList.add('show');
            // Прекращаем наблюдать за элементом, чтобы анимация сработала один раз
            observer.unobserve(entry.target); 
        }
    });
}, {
    threshold: 0.1 // Срабатывает, когда видно хотя бы 10% элемента
});

// Находим все элементы с классом hidden и вешаем на них наблюдателя
const hiddenElements = document.querySelectorAll('.hidden');
hiddenElements.forEach((el) => observer.observe(el));

// --- Эффект печатной машинки в терминале ---
const codeSnippet = `// Оптимизированный алгоритм для ИИ
int minimax(char board[3][3], int depth, bool isMax) {
    int score = evaluate(board);

    // Базовые случаи (победа, поражение, ничья)
    if (score == 10) return score - depth;
    if (score == -10) return score + depth;
    if (isMovesLeft(board) == false) return 0;

    // Ход максимизирующего игрока (ИИ)
    if (isMax) {
        int best = -1000;
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                if (board[i][j] == '_') {
                    board[i][j] = 'X';
                    best = max(best, minimax(board, depth + 1, !isMax));
                    board[i][j] = '_';
                }
            }
        }
        return best;
    }
    // ... логика минимизирующего игрока
}`;

const typewriterElement = document.getElementById('typewriter');
let charIndex = 0;

function typeCode() {
    if (charIndex < codeSnippet.length) {
        // Заменяем переносы строк и пробелы на HTML-сущности для корректного отображения
        let char = codeSnippet.charAt(charIndex);
        if (char === '\n') {
            typewriterElement.innerHTML += '<br>';
        } else if (char === ' ') {
            typewriterElement.innerHTML += '&nbsp;';
        } else {
            // Подсветка синтаксиса на лету (простая)
            if (['int', 'bool', 'char', 'if', 'return', 'for'].includes(codeSnippet.substring(charIndex, charIndex + 4).trim())) {
                typewriterElement.innerHTML += `<span style="color: #c586c0;">${char}</span>`;
            } else {
                typewriterElement.innerHTML += char;
            }
        }
        charIndex++;
        
        // Случайная задержка для реалистичности печати (от 10 до 50 мс)
        setTimeout(typeCode, Math.random() * 40 + 10);
    } else {
        // Когда допечатали, ждем 5 секунд, стираем и начинаем заново
        setTimeout(() => {
            typewriterElement.innerHTML = '';
            charIndex = 0;
            typeCode();
        }, 5000);
    }
}

// Запускаем анимацию печати только когда пользователь доскроллит до терминала
const terminalObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
        if (entry.isIntersecting) {
            // Небольшая задержка перед началом печати
            setTimeout(typeCode, 800); 
            terminalObserver.unobserve(entry.target);
        }
    });
}, { threshold: 0.5 });

const terminalSection = document.querySelector('.terminal-wrapper');
if (terminalSection) {
    terminalObserver.observe(terminalSection);
}