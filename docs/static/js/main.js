// ============================================
// DATA FOUNDATIONS — VANILLA JS
// ============================================

// ============================================
// 1. COPY-TO-CLIPBOARD
// ============================================

document.querySelectorAll('.copy-btn').forEach(button => {
    button.addEventListener('click', function() {
        const targetId = this.getAttribute('data-target');
        const codeBlock = document.getElementById(targetId);
        
        if (codeBlock) {
            const text = codeBlock.textContent;
            
            navigator.clipboard.writeText(text).then(() => {
                const originalText = this.textContent;
                this.textContent = 'Copied ✓';
                this.style.backgroundColor = '#27ae60';
                
                setTimeout(() => {
                    this.textContent = originalText;
                    this.style.backgroundColor = '';
                }, 2000);
            }).catch(() => {
                // Fallback for older browsers
                const textarea = document.createElement('textarea');
                textarea.value = text;
                document.body.appendChild(textarea);
                textarea.select();
                document.execCommand('copy');
                document.body.removeChild(textarea);
                
                this.textContent = 'Copied ✓';
                setTimeout(() => {
                    this.textContent = originalText;
                }, 2000);
            });
        }
    });
});

// ============================================
// 2. HAMBURGER MENU
// ============================================

const hamburger = document.getElementById('hamburger');
const navLinks = document.getElementById('nav-links');

if (hamburger && navLinks) {
    hamburger.addEventListener('click', function() {
        navLinks.classList.toggle('active');
    });
    
    // Close menu when a link is clicked
    navLinks.querySelectorAll('a').forEach(link => {
        link.addEventListener('click', function() {
            navLinks.classList.remove('active');
        });
    });
    
    // Close menu when clicking outside
    document.addEventListener('click', function(e) {
        if (!e.target.closest('.navbar')) {
            navLinks.classList.remove('active');
        }
    });
}

// ============================================
// 3. ACCORDION SECTIONS
// ============================================

// All accordion sections start EXPANDED by default
document.querySelectorAll('.accordion-item').forEach(item => {
    // Ensure initially all items are expanded (NOT collapsed)
    item.classList.remove('collapsed');
    
    const header = item.querySelector('.accordion-header');
    
    if (header) {
        header.addEventListener('click', function() {
            item.classList.toggle('collapsed');
        });
    }
});

// ============================================
// 4. SMOOTH SCROLL FOR ANCHOR LINKS
// ============================================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        const href = this.getAttribute('href');
        
        // Only smooth scroll if it's a same-page anchor
        if (href !== '#' && document.querySelector(href)) {
            e.preventDefault();
            const target = document.querySelector(href);
            
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        }
    });
});

// ============================================
// 5. TABLE OF CONTENTS ACTIVE STATE
// ============================================

// This is handled in the problemset.html template with IntersectionObserver
// The JS is embedded there to keep it close to the TOC generation logic

// ============================================
// 6. INIT ON DOM LOAD
// ============================================

document.addEventListener('DOMContentLoaded', function() {
    console.log('Data Foundations site loaded');
});
