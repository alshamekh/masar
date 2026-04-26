document.addEventListener('DOMContentLoaded', function () {
    const input = document.getElementById('admin-smart-search');
    const box = document.getElementById('admin-smart-results');
    if (!input || !box) return;

    let timer = null;
    let selectedIndex = -1;

    function items() {
        return Array.from(box.querySelectorAll('.smart-item'));
    }

    function highlight(index) {
        items().forEach((el, i) => {
            el.classList.toggle('active', i === index);
        });
    }

    input.addEventListener('input', function () {
        clearTimeout(timer);
        selectedIndex = -1;
        const q = this.value.trim();

        if (!q) {
            box.innerHTML = '';
            box.style.display = 'none';
            return;
        }

        timer = setTimeout(async () => {
            try {
                const res = await fetch(`/smart-search/api/?q=${encodeURIComponent(q)}`);
                const data = await res.json();

                if (!data.results.length) {
                    box.innerHTML = '<div class="smart-empty">لا توجد نتائج</div>';
                    box.style.display = 'block';
                    return;
                }

                box.innerHTML = data.results.map(item => `
                    <a class="smart-item" href="${item.url}">
                        <div class="smart-main">
                            <div class="smart-title">${item.title}</div>
                            <div class="smart-sub">${item.subtitle}</div>
                        </div>
                        <span class="smart-badge">${item.type}</span>
                    </a>
                `).join('');
                box.style.display = 'block';
            } catch (e) {
                box.innerHTML = '<div class="smart-empty">حدث خطأ في البحث</div>';
                box.style.display = 'block';
            }
        }, 200);
    });

    input.addEventListener('keydown', function(e){
        const els = items();
        if (!els.length) return;

        if (e.key === 'ArrowDown') {
            e.preventDefault();
            selectedIndex = Math.min(selectedIndex + 1, els.length - 1);
            highlight(selectedIndex);
        } else if (e.key === 'ArrowUp') {
            e.preventDefault();
            selectedIndex = Math.max(selectedIndex - 1, 0);
            highlight(selectedIndex);
        } else if (e.key === 'Enter') {
            if (selectedIndex >= 0 && els[selectedIndex]) {
                e.preventDefault();
                window.location = els[selectedIndex].href;
            }
        } else if (e.key === 'Escape') {
            box.style.display = 'none';
        }
    });

    document.addEventListener('click', function(e){
        if (!box.contains(e.target) && e.target !== input) {
            box.style.display = 'none';
        }
    });

    input.addEventListener('focus', function(){
        if (box.innerHTML.trim()) box.style.display = 'block';
    });
});
