/**
 * TechShop - Main JavaScript
 * Cart, Search AJAX, Wishlist, Toast, etc.
 */

const getAppUrl = () => {
    let url = document.querySelector('meta[name="app-url"]')?.content || window.location.origin;
    if (window.location.protocol === 'https:' && url.startsWith('http://')) {
        url = url.replace('http://', 'https://');
    }
    return url.replace(/\/+$/, '');
};
const APP_URL = getAppUrl();

/* ===== Toast Notifications ===== */
const Toast = {
    container: null,
    
    init() {
        if (!this.container) {
            this.container = document.createElement('div');
            this.container.className = 'toast-container';
            document.body.appendChild(this.container);
        }
    },
    
    show(message, type = 'success', duration = 3500, title = '') {
        this.init();
        
        const icons = { success: 'fas fa-check-circle', error: 'fas fa-exclamation-circle', warning: 'fas fa-exclamation-triangle', info: 'fas fa-info-circle' };
        const colors = { success: '#2E7D32', error: '#E53935', warning: '#FF6F00', info: '#1565C0' };
        
        const toast = document.createElement('div');
        toast.className = `toast-notification ${type}`;
        const icon = document.createElement('i');
        icon.className = icons[type] || icons.info;
        icon.style.cssText = `color:${colors[type]};font-size:20px;flex-shrink:0`;
        const content = document.createElement('span');
        content.className = 'toast-content';
        if (title) {
            const heading = document.createElement('strong');
            heading.className = 'toast-title';
            heading.textContent = title;
            content.appendChild(heading);
        }
        const text = document.createElement('span');
        text.className = 'toast-message';
        text.textContent = message;
        content.appendChild(text);
        const close = document.createElement('button');
        close.className = 'toast-close';
        close.setAttribute('aria-label', 'Đóng thông báo');
        close.innerHTML = '<i class="fas fa-times"></i>';
        close.addEventListener('click', () => toast.remove());
        toast.append(icon, content, close);
        
        this.container.appendChild(toast);
        
        setTimeout(() => {
            toast.style.animation = 'slideInRight 0.3s ease reverse';
            setTimeout(() => toast.remove(), 300);
        }, duration);
    },
    
    success: (msg) => Toast.show(msg, 'success'),
    error: (msg) => Toast.show(msg, 'error'),
    warning: (msg, title = '') => Toast.show(msg, 'warning', 4500, title),
    info: (msg) => Toast.show(msg, 'info'),
};

/* ===== Cart Functions ===== */
const Cart = {
    count: parseInt(document.querySelector('.cart-count')?.textContent || '0'),
    
    updateCount(count) {
        this.count = count;
        document.querySelectorAll('.cart-count').forEach(el => {
            el.textContent = count;
            el.style.display = count > 0 ? 'flex' : 'none';
        });
    },
    
    async add(productId, quantity = 1, btn = null, variantParam = null) {
        if (btn) {
            btn.disabled = true;
            btn.innerHTML = '<i class="fas fa-spinner fa-spin me-1"></i>Đang thêm...';
        }
        
        try {
            const params = {
                product_id: productId,
                quantity: quantity,
                 csrf_token: getCsrf()
            };
            if (variantParam) {
                if (typeof variantParam === 'object') {
                    if (variantParam.variantId) params.variant_id = variantParam.variantId;
                    if (variantParam.variant) params.variant = variantParam.variant;
                    if (variantParam.color) params.color = variantParam.color;
                } else {
                    params.variant_id = variantParam;
                }
            }
            const res = await fetch(new URL('cart/add', `${APP_URL}/`).toString(), {
                method: 'POST',
                credentials: 'same-origin',
                headers: { 'Content-Type': 'application/x-www-form-urlencoded', 'Accept': 'application/json', 'X-Requested-With': 'XMLHttpRequest' },
                body: new URLSearchParams(params)
            });
            const raw = await res.text();
            let data = null;
            try { data = JSON.parse(raw); } catch (_) {}
            if (!data) throw new Error(res.status >= 500 ? 'Máy chủ đang gặp sự cố. Vui lòng thử lại sau.' : (res.status === 403 ? 'Phiên làm việc đã hết hạn. Vui lòng tải lại trang.' : 'Phản hồi máy chủ không hợp lệ.'));
            
            if (data.success) {
                Toast.success(data.message);
                this.updateCount(data.cartCount);
                this.animateCartIcon();
            } else {
                Toast.error(data.message);
            }
        } catch (e) {
            Toast.error(e?.message || 'Không thể xử lý phản hồi từ máy chủ. Vui lòng thử lại.');
        }
        
        if (btn) {
            btn.disabled = false;
            btn.innerHTML = '<i class="fas fa-cart-plus me-1"></i>Thêm vào giỏ';
        }
    },
    
    animateCartIcon() {
        const icon = document.querySelector('.cart-icon');
        if (icon) {
            icon.classList.add('shake');
            setTimeout(() => icon.classList.remove('shake'), 600);
        }
    },
    
    async updateQuantity(itemId, quantity) {
        try {
            const res = await fetch(`${APP_URL}/cart/update`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/x-www-form-urlencoded', 'Accept': 'application/json', 'X-Requested-With': 'XMLHttpRequest' },
                body: new URLSearchParams({ item_id: itemId, quantity, csrf_token: getCsrf() })
            });
            const data = await res.json();
            if (!data.success) {
                if (data.stockExceeded) {
                    const input = document.querySelector(`input[data-item="${itemId}"]`);
                    if (input) {
                        input.max = data.stockQuantity;
                        input.value = Math.min(parseInt(input.value, 10) || 1, data.stockQuantity);
                    }
                    Toast.warning(data.message, 'Số lượng vượt quá tồn kho');
                } else {
                    Toast.error(data.message || 'Không thể cập nhật số lượng sản phẩm.');
                }
                return;
            }
            if (data.success) {
                document.querySelector('#subtotal')?.textContent !== undefined && (document.querySelector('#subtotal').textContent = data.subtotal);
                document.querySelector('#shipping-fee')?.textContent !== undefined && (document.querySelector('#shipping-fee').textContent = data.shippingFee);
                
                // Cập nhật chiết khấu động
                const discountRow = document.querySelector('#discount-row');
                const discountAmount = document.querySelector('#discount-amount');
                const appliedCoupon = document.querySelector('#applied-coupon');
                if (discountRow) {
                    if (data.discountRaw > 0) {
                        discountRow.classList.remove('d-none');
                        if (discountAmount) discountAmount.textContent = data.discount;
                        if (appliedCoupon && data.couponCode) appliedCoupon.textContent = data.couponCode;
                    } else {
                        discountRow.classList.add('d-none');
                        if (appliedCoupon && appliedCoupon.textContent !== '') {
                            location.reload();
                            return;
                        }
                    }
                }
                
                document.querySelector('#total-amount')?.textContent !== undefined && (document.querySelector('#total-amount').textContent = data.total);
                
                // Update item row subtotal
                const itemTotalEl = document.querySelector(`.item-total[data-item="${itemId}"]`);
                if (itemTotalEl && data.itemTotal) {
                    itemTotalEl.textContent = '= ' + data.itemTotal;
                }
                
                this.updateCount(data.cartCount);
            }
        } catch(e) {}
    },
    
    async remove(itemId) {
        try {
            await fetch(`${APP_URL}/cart/remove`, {
                method: 'POST',
                headers: { 
                    'Content-Type': 'application/x-www-form-urlencoded',
                    'X-Requested-With': 'XMLHttpRequest'
                },
                body: new URLSearchParams({ item_id: itemId, csrf_token: getCsrf() })
            });
            window.location.reload();
        } catch(e) {
            window.location.reload();
        }
    }
};

/* ===== Variant Picker Popup =====
 * Popup chọn phiên bản (màu/dung lượng/SKU) hiện khi khách bấm
 * "Thêm vào giỏ" từ thẻ sản phẩm ở trang chủ/danh mục.
 * Dữ liệu phiên bản lấy từ API /products/variants/{id} (do Admin cấu hình).
 */
const VariantPicker = {
    open(productId, quantity = 1, btn = null) {
        const url = `${APP_URL}/products/variants/${productId}`;
        fetch(url, { headers: { 'X-Requested-With': 'XMLHttpRequest', 'Accept': 'application/json' }, credentials: 'same-origin' })
            .then(async res => { const raw = await res.text(); let data = null; try { data = JSON.parse(raw); } catch (_) {} if (!data) throw new Error(res.status >= 500 ? 'Máy chủ đang gặp sự cố. Vui lòng thử lại sau.' : 'Không đọc được dữ liệu phiên bản sản phẩm.'); return data; })
            .then(data => {
                if (!data.success) {
                    Toast.error(data.message || 'Không tải được phiên bản sản phẩm');
                    return;
                }
                const hasSkus = (data.skus || []).length > 0;
                const hasColors = (data.colors || []).length > 0;
                const hasCapacities = (data.capacities || []).length > 0;
                if (!hasSkus && !hasColors && !hasCapacities) {
                    // Sản phẩm không có phiên bản nào do Admin cấu hình: thêm thẳng
                    Cart.add(productId, quantity, btn, null);
                    return;
                }
                this.show(data, quantity, btn);
            })
            .catch(error => Toast.error(error.message || 'Không thể tải phiên bản sản phẩm.'));
    },

    show(data, quantity = 1, btn = null) {
        document.getElementById('variant-picker-overlay')?.remove();
        const hasSkus = (data.skus || []).length > 0;
        const hasColors = (data.colors || []).length > 0;
        const hasCapacities = (data.capacities || []).length > 0;

        const overlay = document.createElement('div');
        overlay.id = 'variant-picker-overlay';

        const colorOptions = (data.colors || []).map((c, i) => `
            <button type="button" class="vp-option vp-color${i === 0 ? ' active' : ''}" data-name="${this.esc(c.name)}">
                <span class="vp-color-swatch" style="background:${this.esc(c.hex || '#777777')}"></span>
                <span>${this.esc(c.name)}</span>
            </button>`).join('');

        const capOptions = (data.capacities || []).map((c, i) => `
            <button type="button" class="vp-option vp-cap${i === 0 ? ' active' : ''}" data-label="${this.esc(c.label)}" data-diff="${c.diff || 0}">
                <span class="vp-opt-label">${this.esc(c.label)}</span>
                <span class="vp-opt-price">${this.fmt(c.price)}</span>
            </button>`).join('');

        const skuOptions = (data.skus || []).map(s => `
            <option value="${s.id}" data-price="${s.price}" data-stock="${s.stock}" ${s.stock < 1 ? 'disabled' : ''}>
                ${this.esc(s.name)} · ${this.esc(s.sku)} · ${this.fmt(s.price)}${s.stock < 1 ? ' — Hết hàng' : ''}
            </option>`).join('');

        overlay.innerHTML = `
        <div class="vp-backdrop" data-vp-close></div>
        <div class="vp-dialog" role="dialog" aria-modal="true" aria-label="Chọn phiên bản sản phẩm">
            <button type="button" class="vp-close" data-vp-close aria-label="Đóng">&times;</button>
            <div class="vp-head">
                <img src="${this.esc(data.product.image)}" alt="${this.esc(data.product.name)}">
                <div class="vp-head-info">
                    <div class="vp-name">${this.esc(data.product.name)}</div>
                    <div class="vp-price" id="vp-price">${this.fmt(data.product.base_price)}</div>
                    <div class="vp-stock" id="vp-stock"></div>
                </div>
            </div>

            ${hasSkus ? `
            <div class="vp-group">
                <div class="vp-group-title">Chọn phiên bản / SKU</div>
                <select id="vp-sku" class="vp-select">
                    <option value="">-- Chọn phiên bản --</option>
                    ${skuOptions}
                </select>
            </div>` : ''}

            ${hasCapacities ? `
            <div class="vp-group">
                <div class="vp-group-title">Dung lượng</div>
                <div class="vp-options">${capOptions}</div>
            </div>` : ''}

            ${hasColors ? `
            <div class="vp-group">
                <div class="vp-group-title">Màu sắc</div>
                <div class="vp-options">${colorOptions}</div>
            </div>` : ''}

            <div class="vp-group">
                <div class="vp-group-title">Số lượng</div>
                <div class="vp-qty">
                    <button type="button" class="vp-qty-btn" data-vp-qty="-1">−</button>
                    <input type="number" id="vp-qty" class="vp-qty-input" value="${quantity}" min="1" max="${Math.max(1, data.product.stock_quantity || 1)}">
                    <button type="button" class="vp-qty-btn" data-vp-qty="1">+</button>
                </div>
            </div>

            <div class="vp-actions">
                <button type="button" class="vp-btn vp-btn-secondary" data-vp-close>Tiếp tục mua sắm</button>
                <button type="button" class="vp-btn vp-btn-primary" id="vp-add">Thêm vào giỏ hàng</button>
            </div>
        </div>`;

        document.body.appendChild(overlay);
        document.body.style.overflow = 'hidden';

        const close = () => { overlay.remove(); document.body.style.overflow = ''; };
        overlay.querySelectorAll('[data-vp-close]').forEach(el => el.addEventListener('click', close));
        document.addEventListener('keydown', function escHandler(e) {
            if (e.key === 'Escape') { close(); document.removeEventListener('keydown', escHandler); }
        });

        const skuSelect = overlay.querySelector('#vp-sku');
        const priceEl = overlay.querySelector('#vp-price');
        const stockEl = overlay.querySelector('#vp-stock');
        const state = { price: data.product.base_price, stock: data.product.stock_quantity };

        const refresh = () => {
            let price = data.product.base_price;
            let stock = data.product.stock_quantity;
            if (skuSelect && skuSelect.value) {
                const opt = skuSelect.selectedOptions[0];
                price = parseFloat(opt.dataset.price);
                stock = parseInt(opt.dataset.stock);
            } else {
                const cap = overlay.querySelector('.vp-cap.active');
                if (cap) price += parseFloat(cap.dataset.diff || 0);
                if (skuSelect) { stock = 0; }
            }
            state.price = price;
            state.stock = stock;
            const qtyInput = overlay.querySelector('#vp-qty');
            qtyInput.max = Math.max(1, stock || 1);
            qtyInput.value = Math.min(Math.max(1, parseInt(qtyInput.value) || 1), Math.max(1, stock || 1));
            priceEl.textContent = this.fmt(price);
            if (skuSelect) {
                if (!skuSelect.value) {
                    stockEl.textContent = 'Vui lòng chọn phiên bản';
                    stockEl.classList.add('vp-stock-warn');
                } else {
                    stockEl.classList.remove('vp-stock-warn');
                    stockEl.textContent = stock > 0 ? `Còn ${stock} sản phẩm` : 'Phiên bản này hết hàng';
                }
            } else {
                stockEl.textContent = stock > 0 ? `Còn ${stock} sản phẩm` : 'Hết hàng';
            }
        };
        refresh();

        overlay.querySelectorAll('.vp-option').forEach(opt => {
            opt.addEventListener('click', () => {
                const group = opt.closest('.vp-options');
                group.querySelectorAll('.vp-option').forEach(o => o.classList.remove('active'));
                opt.classList.add('active');
                // Đổi ảnh theo màu nếu có
                if (opt.classList.contains('vp-color')) {
                    const colorData = (data.colors || []).find(c => c.name === opt.dataset.name);
                    if (colorData && colorData.image) overlay.querySelector('.vp-head img').src = colorData.image;
                }
                refresh();
            });
        });

        skuSelect?.addEventListener('change', refresh);

        overlay.querySelectorAll('[data-vp-qty]').forEach(b => {
            b.addEventListener('click', () => {
                const input = overlay.querySelector('#vp-qty');
                const max = Math.max(1, state.stock || 1);
                const next = Math.max(1, (parseInt(input.value) || 1) + parseInt(b.dataset.vpQty));
                input.value = Math.min(next, max);
                if (next > max) Toast.warning(`Chỉ còn ${max} sản phẩm trong kho`);
            });
        });
        overlay.querySelector('#vp-qty').addEventListener('input', function () {
            const max = Math.max(1, state.stock || 1);
            if (parseInt(this.value) > max) { this.value = max; Toast.warning(`Chỉ còn ${max} sản phẩm trong kho`); }
            if (parseInt(this.value) < 1 || !this.value) this.value = 1;
        });

        overlay.querySelector('#vp-add').addEventListener('click', async () => {
            const variantText = [
                overlay.querySelector('.vp-cap.active')?.dataset.label || '',
                overlay.querySelector('.vp-color.active')?.dataset.name || ''
            ].filter(Boolean).join(' / ');
            const requestedQuantity = Math.max(1, parseInt(overlay.querySelector('#vp-qty').value) || 1);
            if (state.stock < 1) { Toast.error('Sản phẩm đã hết hàng'); return; }
            if (requestedQuantity > state.stock) { Toast.warning(`Chỉ còn ${state.stock} sản phẩm trong kho`); return; }

            const params = {
                product_id: data.product.id,
                quantity: requestedQuantity,
                variant_id: skuSelect ? skuSelect.value : '',
                variant: variantText,
                csrf_token: getCsrf()
            };

            if (skuSelect && !params.variant_id) {
                Toast.warning('Vui lòng chọn phiên bản sản phẩm');
                skuSelect.focus();
                return;
            }

            const addBtn = overlay.querySelector('#vp-add');
            close();
            await Cart.add(data.product.id, params.quantity, null, {variantId: params.variant_id, variant: params.variant});
        });
    },

    esc(str) {
        return String(str ?? '').replace(/[&<>"']/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
    },

    fmt(num) {
        return new Intl.NumberFormat('vi-VN').format(Math.round(num || 0)) + '₫';
    }
};

/* ===== Wishlist ===== */
const Wishlist = {
    async toggle(productId, btn) {
        try {
            const res = await fetch(`${APP_URL}/wishlist/toggle`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
                body: new URLSearchParams({ product_id: productId, csrf_token: getCsrf() })
            });
            const data = await res.json();
            if (data.success) {
                const icon = btn.querySelector('i');
                const actionsContainer = btn.closest('.product-card-actions');
                if (data.added) { 
                    if (icon) icon.className = 'fas fa-heart'; 
                    btn.classList.add('active'); 
                    btn.title = 'Bỏ yêu thích';
                    if (actionsContainer) actionsContainer.classList.add('has-active');
                } else { 
                    if (icon) icon.className = 'far fa-heart'; 
                    btn.classList.remove('active'); 
                    btn.title = 'Yêu thích';
                    if (actionsContainer) actionsContainer.classList.remove('has-active');
                }
                Toast.show(data.message, data.added ? 'success' : 'info');
            } else if (res.status === 302 || !data.success) {
                window.location.href = `${APP_URL}/auth/login`;
            }
        } catch(e) {}
    }
};

/* ===== AJAX Live Search (Desktop & Mobile) ===== */
const Search = {
    instances: [],
    
    init() {
        const searchConfigs = [
            { input: document.querySelector('#search-input'), suggestions: document.querySelector('#search-suggestions') },
            { input: document.querySelector('#search-input-mobile'), suggestions: document.querySelector('#search-suggestions-mobile') }
        ];

        searchConfigs.forEach(cfg => {
            if (!cfg.input || !cfg.suggestions) return;

            let timeout = null;
            const input = cfg.input;
            const suggestions = cfg.suggestions;

            input.addEventListener('input', () => {
                const q = input.value.trim();
                clearTimeout(timeout);
                
                if (q.length < 2) {
                    suggestions.classList.remove('show');
                    suggestions.innerHTML = '';
                    return;
                }

                suggestions.innerHTML = '<div class="p-3 text-muted text-center" style="font-size:13px"><i class="fas fa-spinner fa-spin me-2 text-danger"></i>Đang tìm kiếm sản phẩm...</div>';
                suggestions.classList.add('show');

                timeout = setTimeout(async () => {
                    try {
                        const res = await fetch(`${APP_URL}/search?q=${encodeURIComponent(q)}&ajax=1`, {
                            headers: { 'X-Requested-With': 'XMLHttpRequest' }
                        });
                        const data = await res.json();
                        Search.render(suggestions, data.products || [], q);
                    } catch(e) {
                        suggestions.classList.remove('show');
                    }
                }, 250);
            });

            input.addEventListener('focus', () => {
                const q = input.value.trim();
                if (q.length >= 2 && suggestions.children.length > 0) {
                    suggestions.classList.add('show');
                }
            });

            input.addEventListener('keydown', (e) => {
                if (e.key === 'Enter') {
                    suggestions.classList.remove('show');
                    const val = input.value.trim();
                    if (val) {
                        window.location.href = `${APP_URL}/search?q=${encodeURIComponent(val)}`;
                    }
                }
                if (e.key === 'Escape') {
                    suggestions.classList.remove('show');
                }
            });
        });

        document.querySelectorAll('.mobile-search-form, .desktop-search-wrapper').forEach(form => {
            form.addEventListener('submit', (e) => {
                const input = form.querySelector('input[name="q"]');
                if (input && !input.value.trim()) {
                    e.preventDefault();
                }
            });
        });

        document.addEventListener('click', (e) => {
            if (!e.target.closest('.search-wrapper') && !e.target.closest('.mobile-search-form') && !e.target.closest('.mobile-search-bar-row')) {
                document.querySelectorAll('.search-suggestions').forEach(el => el.classList.remove('show'));
            }
        });
    },

    render(suggestions, products, q) {
        if (!products.length) {
            suggestions.innerHTML = `<div class="p-3 text-muted text-center" style="font-size:13px"><i class="fas fa-search me-2"></i>Không tìm thấy sản phẩm nào khớp với "<strong>${q}</strong>"</div>`;
        } else {
            const listHtml = products.map(p => `
                <a href="${p.url}" class="suggestion-item text-decoration-none">
                    <img src="${p.image}" alt="${p.name}" onerror="this.onerror=null;this.src='data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI0MDAiIGhlaWdodD0iNDAwIiB2aWV3Qm94PSIwIDAgNDAwIDQwMCI+PHJlY3Qgd2lkdGg9IjQwMCIgaGVpZ2h0PSI0MDAiIGZpbGw9IiNmNWY1ZjUiLz48Y2lyY2xlIGN4PSIyMDAiIGN5PSIxNjAiIHI9IjUwIiBmaWxsPSIjZTBlMGUwIi8+PGNpcmNsZSBjeD0iMjAwIiBjeT0iMTYwIiByPSIzMCIgZmlsbD0iIzk5OTk5OSIvPjxwYXRoIGQ9Ik0xNDAgMjIwSDI2MlYyODBoLTEyMlYyMjB6IiBmaWxsPSIjOTk5OTk5Ii8+PC9zdmc+'">
                    <div style="flex:1; min-width:0;">
                        <div class="suggestion-item-name text-truncate text-dark fw-bold mb-1">${p.name}</div>
                        <div class="d-flex gap-2 align-items-center">
                            <span class="suggestion-item-price text-danger fw-bold">${p.price}</span>
                            ${p.brand ? `<span class="badge bg-light text-secondary border" style="font-size:10px;">${p.brand}</span>` : ''}
                        </div>
                    </div>
                    <i class="fas fa-chevron-right text-muted" style="font-size:11px;"></i>
                </a>
            `).join('');

            const viewAll = `
                <a href="${APP_URL}/search?q=${encodeURIComponent(q)}" class="suggestion-item text-decoration-none justify-content-center text-danger fw-bold bg-light py-2" style="font-size:12.5px;">
                    <i class="fas fa-search me-2"></i>Xem tất cả kết quả cho "${q}"
                </a>
            `;
            suggestions.innerHTML = listHtml + viewAll;
        }
        suggestions.classList.add('show');
    }
};

/* ===== Gallery (Product Detail) ===== */
const Gallery = {
    init() {
        const mainImg = document.querySelector('#gallery-main');
        const thumbs = document.querySelectorAll('.gallery-thumb');
        
        if (!mainImg) return;
        
        thumbs.forEach(thumb => {
            thumb.addEventListener('click', () => {
                mainImg.src = thumb.dataset.full || thumb.querySelector('img').src;
                thumbs.forEach(t => t.classList.remove('active'));
                thumb.classList.add('active');
            });
        });
    }
};

/* ===== Quantity Selector ===== */
const Quantity = {
    init() {
        document.querySelectorAll('.qty-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                const input = btn.closest('.product-quantity-selector')?.querySelector('.qty-input');
                if (!input) return;
                
                let val = parseInt(input.value) || 1;
                const max = parseInt(input.max) || 999;
                const min = parseInt(input.min) || 1;
                
                if (btn.dataset.action === 'increase') val = Math.min(val + 1, max);
                else val = Math.max(val - 1, min);
                
                input.value = val;
            });
        });
    }
};

/* ===== Coupon Apply ===== */
const Coupon = {
    async apply() {
        const code = document.querySelector('#coupon-code')?.value?.trim();
        const amount = parseFloat(document.querySelector('#subtotal-raw')?.value || 0);
        
        if (!code) { Toast.warning('Vui lòng nhập mã giảm giá'); return; }
        
        const btn = document.querySelector('#apply-coupon-btn');
        if (btn) { btn.disabled = true; btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i>'; }
        
        try {
            const res = await fetch(`${APP_URL}/checkout/apply-coupon`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
                body: new URLSearchParams({ coupon_code: code, order_amount: amount, csrf_token: getCsrf() })
            });
            const data = await res.json();
            
            if (data.success) {
                Toast.success(data.message);
                document.querySelector('#discount-row')?.classList.remove('d-none');
                document.querySelector('#discount-amount') && (document.querySelector('#discount-amount').textContent = data.discount);
                document.querySelector('#applied-coupon') && (document.querySelector('#applied-coupon').textContent = data.couponCode);
                // Recalculate total
                const subtotal = parseFloat(document.querySelector('#subtotal-raw')?.value || 0);
                const shipping = parseFloat(document.querySelector('#shipping-raw')?.value || 0);
                const discount = parseFloat(data.discountRaw || 0);
                const total = subtotal + shipping - discount;
                document.querySelector('#total-amount') && (document.querySelector('#total-amount').textContent = formatPrice(total));
                setTimeout(() => location.reload(), 1000);
            } else {
                Toast.error(data.message);
            }
        } catch(e) { Toast.error('Lỗi kết nối'); }
        
        if (btn) { btn.disabled = false; btn.innerHTML = 'Áp dụng'; }
    },
    
    async remove() {
        const btn = document.querySelector('#remove-coupon-btn');
        if (btn) { btn.disabled = true; btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i>'; }
        
        try {
            const res = await fetch(`${APP_URL}/checkout/remove-coupon`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
                body: new URLSearchParams({ csrf_token: getCsrf() })
            });
            const data = await res.json();
            
            if (data.success) {
                Toast.success(data.message);
                setTimeout(() => location.reload(), 800);
            } else {
                Toast.error(data.message || 'Lỗi khi gỡ mã giảm giá');
            }
        } catch(e) { Toast.error('Lỗi kết nối'); }
        
        if (btn) { btn.disabled = false; btn.innerHTML = 'Hủy'; }
    }
};

/* ===== Back to Top ===== */
const BackToTop = {
    btn: null,
    init() {
        this.btn = document.querySelector('.back-to-top');
        if (!this.btn) return;
        
        window.addEventListener('scroll', () => {
            this.btn.classList.toggle('show', window.scrollY > 400);
        });
        
        this.btn.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }
};

/* ===== Countdown Timer (Hot Deal) ===== */
const Timer = {
    init() {
        const timerEl = document.querySelector('#countdown-timer');
        if (!timerEl) return;
        
        const endTime = new Date(timerEl.dataset.end || '').getTime();
        
        const update = () => {
            const now = Date.now();
            const diff = Math.max(0, endTime - now);
            
            const h = Math.floor(diff / 3600000);
            const m = Math.floor((diff % 3600000) / 60000);
            const s = Math.floor((diff % 60000) / 1000);
            
            const fmt = n => String(n).padStart(2, '0');
            
            const hEl = timerEl.querySelector('.timer-h');
            const mEl = timerEl.querySelector('.timer-m');
            const sEl = timerEl.querySelector('.timer-s');
            
            if (hEl) hEl.textContent = fmt(h);
            if (mEl) mEl.textContent = fmt(m);
            if (sEl) sEl.textContent = fmt(s);
            
            if (diff === 0) clearInterval(interval);
        };
        
        const interval = setInterval(update, 1000);
        update();
    }
};

/* ===== Cart Page Actions ===== */
function initCartPage() {
    // Update qty
    document.querySelectorAll('.cart-qty-input').forEach(input => {
        let timeout;
        input.addEventListener('change', () => {
            clearTimeout(timeout);
            timeout = setTimeout(() => {
                Cart.updateQuantity(input.dataset.item, input.value);
            }, 500);
        });
    });
    
    // Remove item
    document.querySelectorAll('.cart-remove-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            if (confirm('Xóa sản phẩm này khỏi giỏ hàng?')) {
                btn.disabled = true;
                btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i>';
                Cart.remove(btn.dataset.item);
            }
        });
    });
}

/* ===== Payment Method Selection ===== */
function initPaymentMethods() {
    document.querySelectorAll('.payment-method-card').forEach(card => {
        card.addEventListener('click', () => {
            document.querySelectorAll('.payment-method-card').forEach(c => c.classList.remove('selected'));
            card.classList.add('selected');
            const radio = card.querySelector('input[type="radio"]');
            if (radio) radio.checked = true;
            
            // Show/hide bank info
            const method = card.dataset.method;
            document.querySelectorAll('.payment-info').forEach(el => el.classList.add('d-none'));
            const info = document.querySelector(`#payment-info-${method}`);
            if (info) info.classList.remove('d-none');
        });
    });
}

/* ===== Utilities ===== */
function getCsrf() {
    const meta = document.querySelector('meta[name="csrf-token"]')?.content || '';
    if (meta && !meta.includes('<')) return meta;
    const embedded = meta.match(/name=["']csrf_token["'][^>]*value=["']([^"']+)/i);
    return embedded?.[1] || document.querySelector('input[name="csrf_token"]')?.value || '';
}

function formatPrice(amount) {
    return new Intl.NumberFormat('vi-VN').format(amount) + '₫';
}

function animateNumber(el, target, duration = 800) {
    const start = 0;
    const startTime = performance.now();
    
    const update = (currentTime) => {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        el.textContent = Math.floor(start + eased * (target - start)).toLocaleString();
        if (progress < 1) requestAnimationFrame(update);
    };
    
    requestAnimationFrame(update);
}

/* ===== Product Review Form ===== */
function initReviewForm() {
    const stars = document.querySelectorAll('.review-star');
    const ratingInput = document.querySelector('#review-rating');
    
    if (!stars.length) return;
    
    stars.forEach(star => {
        star.addEventListener('mouseover', () => {
            const rating = star.dataset.rating;
            stars.forEach(s => {
                s.classList.toggle('active', s.dataset.rating <= rating);
            });
        });
        
        star.addEventListener('click', () => {
            const rating = star.dataset.rating;
            if (ratingInput) ratingInput.value = rating;
        });
        
        star.addEventListener('mouseleave', () => {
            const selected = ratingInput?.value || 0;
            stars.forEach(s => s.classList.toggle('active', s.dataset.rating <= selected));
        });
    });
    
    const form = document.querySelector('#review-form');
    if (!form) return;
    
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const btn = form.querySelector('[type="submit"]');
        btn.disabled = true;
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Đang gửi...';
        
        try {
            const res = await fetch(form.action, {
                method: 'POST',
                body: new FormData(form)
            });
            const data = await res.json();
            
            if (data.success) {
                Toast.success(data.message);
                form.reset();
                stars.forEach(s => s.classList.remove('active'));
            } else {
                Toast.error(data.message || 'Gửi đánh giá thất bại');
            }
        } catch(e) { Toast.error('Lỗi kết nối'); }
        
        btn.disabled = false;
        btn.innerHTML = 'Gửi đánh giá';
    });
}

/* ===== Initialize ===== */
document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('form[method="get"]').forEach(form => {
        form.querySelectorAll('input[type="radio"][name="category"], input[type="radio"][name="brand"]').forEach(input => {
            input.addEventListener('change', () => form.submit());
        });
    });

    Search.init();
    Gallery.init();
    Quantity.init();
    BackToTop.init();
    Timer.init();
    initCartPage();
    initPaymentMethods();
    initReviewForm();
    
    // Add to cart buttons
    document.querySelectorAll('.btn-add-cart').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const productId = btn.dataset.product;
            const onDetailPage = typeof window.getSelectedVariantInfo === 'function';
            if (!onDetailPage) {
                // Thêm giỏ từ thẻ sản phẩm ở trang chủ/danh mục: mở popup chọn phiên bản
                VariantPicker.open(productId, 1, btn);
                return;
            }
            const qty = parseInt(document.querySelector('.qty-input')?.value || 1);
            const variantInfo = window.getSelectedVariantInfo();
            if (variantInfo.missingVariant) {
                Toast.warning('Vui lòng chọn phiên bản sản phẩm trước khi thêm vào giỏ hàng');
                document.getElementById('sku-variant-select')?.focus();
                return;
            }
            Cart.add(productId, qty, btn, variantInfo);
        });
    });

    // Buy now buttons
    document.querySelectorAll('.btn-buy-now').forEach(btn => {
        btn.addEventListener('click', async (e) => {
            e.preventDefault();
            if (btn.disabled) return;

            const originalText = btn.innerHTML;
            btn.disabled = true;
            btn.innerHTML = '<i class="fas fa-spinner fa-spin me-1"></i>Đang xử lý...';

            const productId = btn.dataset.product;
            const qty = parseInt(document.querySelector('.qty-input')?.value || 1);
            const variantInfo = typeof window.getSelectedVariantInfo === 'function' ? window.getSelectedVariantInfo() : null;
            if (variantInfo && variantInfo.missingVariant) {
                Toast.warning('Vui lòng chọn phiên bản sản phẩm trước khi mua');
                document.getElementById('sku-variant-select')?.focus();
                btn.disabled = false;
                btn.innerHTML = originalText;
                return;
            }

            const params = {
                product_id: productId,
                quantity: qty,
                variant_id: (variantInfo && variantInfo.variantId) ? variantInfo.variantId : '',
                variant: (variantInfo && variantInfo.variant) ? variantInfo.variant : '',
                csrf_token: getCsrf()
            };
            
            try {
                // Build the endpoint on the current origin. This prevents a
                // www/non-www or proxy host mismatch from dropping session
                // cookies when credentials: same-origin is used.
                const appPath = new URL(APP_URL, window.location.origin).pathname.replace(/\/+$/, '');
                const buyNowUrl = new URL(`${appPath}/checkout/buy-now`, window.location.origin).toString();
                const res = await fetch(buyNowUrl, {
                    method: 'POST',
                    cache: 'no-store',
                    credentials: 'same-origin',
                    headers: { 'Content-Type': 'application/x-www-form-urlencoded', 'Accept': 'application/json', 'X-Requested-With': 'XMLHttpRequest' },
                    body: new URLSearchParams(params)
                });
                const raw = await res.text();
                let data = null;
                try { data = JSON.parse(raw); } catch (_) {}
                if (!data) {
                    throw new Error(res.status >= 500
                        ? 'Máy chủ đang gặp sự cố. Vui lòng thử lại sau.'
                        : res.status === 403
                            ? 'Phiên làm việc đã hết hạn. Vui lòng tải lại trang.'
                            : 'Phản hồi máy chủ không hợp lệ.');
                }
                if (data.success) {
                    window.location.href = `${APP_URL}/checkout`;
                } else {
                    if (res.status === 403 && data.code === 'CSRF_INVALID') {
                        Toast.warning('Phiên bảo mật đã thay đổi. Đang tải lại trang...');
                        setTimeout(() => window.location.reload(), 500);
                        return;
                    }
                    Toast.error(data.message || (res.status === 403
                        ? 'Phiên làm việc đã hết hạn. Vui lòng tải lại trang.'
                        : 'Lỗi xử lý mua ngay'));
                }
            } catch(err) {
                Toast.error(err?.message || 'Không thể xử lý phản hồi từ máy chủ.');
            } finally {
                btn.disabled = false;
                btn.innerHTML = originalText;
            }
        });
    });
    
    // Wishlist buttons
    document.querySelectorAll('.btn-wishlist').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            Wishlist.toggle(btn.dataset.product, btn);
        });
    });
    
    // Apply coupon
    document.querySelector('#apply-coupon-btn')?.addEventListener('click', () => Coupon.apply());
    document.querySelector('#remove-coupon-btn')?.addEventListener('click', () => Coupon.remove());
    document.querySelector('#coupon-code')?.addEventListener('keypress', (e) => { if (e.key === 'Enter') Coupon.apply(); });
    
    // Newsletter signup
    const newsletterBtn = document.querySelector('#newsletter-btn');
    const newsletterEmail = document.querySelector('#newsletter-email');
    if (newsletterBtn && newsletterEmail) {
        const subscribe = async () => {
            const email = newsletterEmail.value.trim();
            if (!email) {
                Toast.warning('Vui lòng nhập địa chỉ email');
                return;
            }
            
            newsletterBtn.disabled = true;
            const originalText = newsletterBtn.textContent;
            newsletterBtn.textContent = 'Đang gửi...';
            
            try {
                const res = await fetch(`${APP_URL}/home/subscribe`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
                    body: new URLSearchParams({
                        email: email,
                        csrf_token: getCsrf()
                    })
                });
                const data = await res.json();
                if (data.success) {
                    Toast.success(data.message);
                    newsletterEmail.value = '';
                } else {
                    Toast.error(data.message || 'Đăng ký thất bại');
                }
            } catch (err) {
                Toast.error('Lỗi kết nối. Vui lòng thử lại.');
            } finally {
                newsletterBtn.disabled = false;
                newsletterBtn.textContent = originalText;
            }
        };
        newsletterBtn.addEventListener('click', subscribe);
        newsletterEmail.addEventListener('keypress', (e) => { if (e.key === 'Enter') subscribe(); });
    }
    
    // CSS shake animation
    const style = document.createElement('style');
    style.textContent = `
        @keyframes shake { 0%,100%{transform:translateX(0)} 25%{transform:translateX(-4px)} 75%{transform:translateX(4px)} }
        .shake { animation: shake 0.5s ease; }
    `;
    document.head.appendChild(style);
});
