/**
 * Pokémon Battle Game JavaScript
 * Handles client-side interactions and animations
 */

document.addEventListener('DOMContentLoaded', function() {
    
    // Initialize page-specific functionality
    initializePageFeatures();
    
    // Add global event listeners
    addGlobalEventListeners();
    
    // Initialize animations
    initializeAnimations();
});

/**
 * Initialize features based on current page
 */
function initializePageFeatures() {
    const currentPath = window.location.pathname;
    
    if (currentPath.includes('selection') || currentPath.includes('map_selection')) {
        initializeSelectionPage();
    } else if (currentPath.includes('battle')) {
        initializeBattlePage();
    } else if (currentPath.includes('game_over')) {
        initializeGameOverPage();
    } else if (currentPath === '/') {
        initializeMenuPage();
    }
}

/**
 * Initialize selection pages (Pokemon and Map selection)
 */
function initializeSelectionPage() {
    const radios = document.querySelectorAll('.pokemon-radio, .map-radio');
    const continueBtn = document.getElementById('continue-btn');
    
    // Handle radio button changes
    radios.forEach(radio => {
        radio.addEventListener('change', function() {
            if (continueBtn) {
                continueBtn.disabled = false;
                continueBtn.classList.add('pulse-animation');
            }
            
            // Update visual selection
            updateSelectionVisuals(this);
        });
    });
    
    // Add hover effects to selection cards
    const selectionCards = document.querySelectorAll('.pokemon-card, .map-card');
    selectionCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.classList.add('hover-lift');
        });
        
        card.addEventListener('mouseleave', function() {
            this.classList.remove('hover-lift');
        });
    });
}

/**
 * Update visual selection indicators
 */
function updateSelectionVisuals(selectedRadio) {
    // Remove selected class from all cards
    const allCards = document.querySelectorAll('.pokemon-label .card, .map-label .card');
    allCards.forEach(card => {
        card.classList.remove('border-success', 'bg-success', 'bg-opacity-10', 'selected-card');
    });
    
    // Add selected class to chosen card
    if (selectedRadio.checked) {
        const label = selectedRadio.nextElementSibling;
        const card = label.querySelector('.card');
        if (card) {
            card.classList.add('border-success', 'bg-success', 'bg-opacity-10', 'selected-card');
            
            // Add selection animation
            card.style.animation = 'selectBounce 0.6s ease-out';
            setTimeout(() => {
                card.style.animation = '';
            }, 600);
        }
    }
}

/**
 * Initialize battle page features
 */
function initializeBattlePage() {
    // Add hover effects to action buttons
    const actionButtons = document.querySelectorAll('.action-btn');
    actionButtons.forEach(btn => {
        btn.addEventListener('mouseenter', function() {
            this.classList.add('action-hover');
            // Add subtle sound effect opportunity here
        });
        
        btn.addEventListener('mouseleave', function() {
            this.classList.remove('action-hover');
        });
        
        // Add click animation
        btn.addEventListener('click', function() {
            this.classList.add('action-click');
            setTimeout(() => {
                this.classList.remove('action-click');
            }, 200);
        });
    });
    
    // Auto-scroll battle log
    const battleLog = document.querySelector('.battle-log');
    if (battleLog) {
        battleLog.scrollTop = battleLog.scrollHeight;
    }
    
    // Add HP bar animations
    animateHPBars();
    
    // Add turn indicator animation
    animateTurnIndicator();
    
    // Auto-refresh for AI turns (if needed)
    if (document.querySelector('[data-turn="ai"]')) {
        setTimeout(() => {
            const aiButton = document.querySelector('a[href*="ai_turn"]');
            if (aiButton) {
                // Optional: Auto-progress AI turn after delay
                // aiButton.click();
            }
        }, 2000);
    }
}

/**
 * Animate HP bars with smooth transitions
 */
function animateHPBars() {
    const hpBars = document.querySelectorAll('.progress-bar');
    hpBars.forEach(bar => {
        const width = bar.style.width;
        bar.style.width = '0%';
        bar.style.transition = 'width 1s ease-in-out';
        
        setTimeout(() => {
            bar.style.width = width;
        }, 100);
    });
}

/**
 * Animate turn indicator
 */
function animateTurnIndicator() {
    const turnIndicator = document.querySelector('.vs-section small');
    if (turnIndicator) {
        turnIndicator.style.animation = 'fadeInBounce 0.8s ease-out';
    }
}

/**
 * Initialize game over page
 */
function initializeGameOverPage() {
    // Add victory/defeat animations
    const victoryMessage = document.querySelector('.victory-message');
    const defeatMessage = document.querySelector('.defeat-message');
    
    if (victoryMessage) {
        addVictoryEffects();
    } else if (defeatMessage) {
        addDefeatEffects();
    }
    
    // Animate battle statistics
    animateBattleStats();
    
    // Auto-scroll final battle log if too long
    const finalBattleLog = document.querySelector('.battle-log-final');
    if (finalBattleLog && finalBattleLog.scrollHeight > finalBattleLog.clientHeight) {
        finalBattleLog.scrollTop = finalBattleLog.scrollHeight;
    }
}

/**
 * Add victory celebration effects
 */
function addVictoryEffects() {
    const trophyIcon = document.querySelector('.fa-trophy');
    const pokemonSprites = document.querySelectorAll('.pokemon-sprite-large');
    
    if (trophyIcon) {
        trophyIcon.style.animation = 'spin 2s ease-in-out infinite';
    }
    
    // Add subtle celebration animation to winner's pokemon
    const winnerSprite = document.querySelector('.player-summary .pokemon-sprite-large');
    if (winnerSprite) {
        winnerSprite.style.animation = 'celebrationBounce 1s ease-in-out infinite';
    }
}

/**
 * Add defeat effects
 */
function addDefeatEffects() {
    const defeatIcon = document.querySelector('.fa-skull');
    if (defeatIcon) {
        defeatIcon.style.animation = 'shake 0.5s ease-in-out';
    }
}

/**
 * Animate battle statistics with counting effect
 */
function animateBattleStats() {
    const statValues = document.querySelectorAll('.stat-value');
    statValues.forEach(stat => {
        const text = stat.textContent;
        const number = parseInt(text);
        
        if (!isNaN(number) && number > 0) {
            let current = 0;
            const increment = Math.ceil(number / 20);
            const timer = setInterval(() => {
                current += increment;
                if (current >= number) {
                    current = number;
                    clearInterval(timer);
                }
                stat.textContent = current;
            }, 50);
        }
    });
}

/**
 * Initialize menu page features
 */
function initializeMenuPage() {
    // Add entrance animation to main elements
    const mainCard = document.querySelector('.card');
    if (mainCard) {
        mainCard.style.animation = 'slideInUp 0.8s ease-out';
    }
    
    // Add hover effects to start button
    const startButton = document.querySelector('a[href*="player_selection"]');
    if (startButton) {
        startButton.addEventListener('mouseenter', function() {
            this.classList.add('btn-pulse');
        });
        
        startButton.addEventListener('mouseleave', function() {
            this.classList.remove('btn-pulse');
        });
    }
    
    // Animate battle preview icons
    const battlePreviewIcons = document.querySelectorAll('.battle-preview .pokemon-sprite, .vs-indicator');
    battlePreviewIcons.forEach((icon, index) => {
        icon.style.animation = `fadeInScale 0.6s ease-out ${index * 0.2}s both`;
    });
}

/**
 * Add global event listeners
 */
function addGlobalEventListeners() {
    // Add smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
    
    // Add loading states to form submissions
    document.querySelectorAll('form').forEach(form => {
        form.addEventListener('submit', function() {
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn && !submitBtn.disabled) {
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Loading...';
                submitBtn.disabled = true;
            }
        });
    });
}

/**
 * Initialize page animations
 */
function initializeAnimations() {
    // Add CSS animations dynamically
    const style = document.createElement('style');
    style.textContent = `
        @keyframes selectBounce {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }
        
        @keyframes fadeInBounce {
            0% { opacity: 0; transform: translateY(-10px); }
            100% { opacity: 1; transform: translateY(0); }
        }
        
        @keyframes celebrationBounce {
            0%, 100% { transform: scale(1) rotate(0deg); }
            25% { transform: scale(1.1) rotate(-5deg); }
            75% { transform: scale(1.1) rotate(5deg); }
        }
        
        @keyframes shake {
            0%, 100% { transform: translateX(0); }
            25% { transform: translateX(-5px); }
            75% { transform: translateX(5px); }
        }
        
        @keyframes slideInUp {
            0% { opacity: 0; transform: translateY(30px); }
            100% { opacity: 1; transform: translateY(0); }
        }
        
        @keyframes fadeInScale {
            0% { opacity: 0; transform: scale(0.8); }
            100% { opacity: 1; transform: scale(1); }
        }
        
        .hover-lift {
            transform: translateY(-8px) !important;
            transition: transform 0.3s ease;
        }
        
        .action-hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 12px rgba(0,0,0,0.15);
        }
        
        .action-click {
            transform: scale(0.95);
        }
        
        .btn-pulse {
            animation: pulse 1s infinite;
        }
        
        .pulse-animation {
            animation: pulse 0.8s ease-in-out;
        }
    `;
    document.head.appendChild(style);
}

/**
 * Utility function for showing toast notifications
 */
function showToast(message, type = 'info') {
    // Create toast element
    const toast = document.createElement('div');
    toast.className = `toast align-items-center text-white bg-${type} border-0`;
    toast.setAttribute('role', 'alert');
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">
                ${message}
            </div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
        </div>
    `;
    
    // Add to page
    let toastContainer = document.querySelector('.toast-container');
    if (!toastContainer) {
        toastContainer = document.createElement('div');
        toastContainer.className = 'toast-container position-fixed bottom-0 end-0 p-3';
        document.body.appendChild(toastContainer);
    }
    
    toastContainer.appendChild(toast);
    
    // Show toast
    const bsToast = new bootstrap.Toast(toast);
    bsToast.show();
    
    // Remove from DOM after hiding
    toast.addEventListener('hidden.bs.toast', () => {
        toast.remove();
    });
}

/**
 * Utility function for form validation
 */
function validateForm(formElement) {
    const requiredFields = formElement.querySelectorAll('[required]');
    let isValid = true;
    
    requiredFields.forEach(field => {
        if (!field.value.trim()) {
            field.classList.add('is-invalid');
            isValid = false;
        } else {
            field.classList.remove('is-invalid');
        }
    });
    
    return isValid;
}

// Export functions for potential use in other scripts
window.PokemonBattleGame = {
    showToast,
    validateForm
};
