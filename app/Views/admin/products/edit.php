<?php require_once __DIR__ . '/../layouts/header.php'; ?>

<style>
.spec-row {
    display: flex;
    gap: 10px;
    margin-bottom: 10px;
}
.spec-row input {
    flex: 1;
}
.btn-remove-spec {
    background: #FFEBEE;
    color: #E53935;
    border: none;
    width: 38px;
    height: 38px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.2s;
}
.btn-remove-spec:hover {
    background: #E53935;
    color: white;
}
.image-preview-box {
    width: 120px;
    height: 120px;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    background-color: #f8fafc;
    margin-bottom: 12px;
}
.image-preview-box img {
    width: 100%;
    height: 100%;
    object-fit: contain;
}
.sub-images-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(80px, 1fr));
    gap: 10px;
    margin-top: 10px;
}
.sub-image-item {
    position: relative;
    width: 80px;
    height: 80px;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    overflow: hidden;
    background-color: #f8fafc;
}
.sub-image-item img {
    width: 100%;
    height: 100%;
    object-fit: contain;
}
.sub-image-delete {
    position: absolute;
    top: 2px;
    right: 2px;
    width: 20px;
    height: 20px;
    background-color: rgba(229,57,53,0.9);
    color: white;
    border: none;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 10px;
    cursor: pointer;
    transition: background 0.2s;
}
.sub-image-delete:hover {
    background-color: #b71c1c;
}
</style>

<div class="d-flex justify-content-between align-items-center mb-4 flex-wrap gap-2">
    <div>
        <h4 class="mb-0 text-dark fw-bold">Chỉnh sửa sản phẩm</h4>
        <span class="text-muted small">Cập nhật thông tin chi tiết, giá bán và cấu hình của sản phẩm</span>
    </div>
    <div>
        <a href="<?= url('admin/products') ?>" class="btn btn-light border px-4 fw-semibold" style="border-radius:10px;">
            <i class="fas fa-arrow-left me-1"></i>Quay lại
        </a>
    </div>
</div>

<?php if (!empty($errors)): ?>
    <div class="alert alert-danger border-0 p-3 rounded-3 mb-4">
        <h6 class="fw-bold mb-2"><i class="fas fa-exclamation-circle me-1"></i>Vui lòng sửa các lỗi sau:</h6>
        <ul class="mb-0 small ps-3">
            <?php foreach ($errors as $error): ?>
                <li><?= e($error) ?></li>
            <?php endforeach; ?>
        </ul>
    </div>
<?php endif; ?>

<form action="<?= url('admin/products/edit/' . $product['id']) ?>" method="POST" enctype="multipart/form-data">
    <?= csrfToken() ?>

    <div class="row g-4">
        <!-- Main Form (Left) -->
        <div class="col-lg-8">
            <!-- Basic Info Card -->
            <div class="admin-card mb-4">
                <div class="admin-card-header d-flex justify-content-between align-items-center">
                    <h5 class="admin-card-title mb-0">SKU và tồn kho theo biến thể</h5>
                    <button type="button" class="btn btn-outline-primary btn-sm" onclick="addSkuVariantRow()">Thêm SKU</button>
                </div>
                <div class="admin-card-body"><p class="small text-muted">Mỗi dòng là một lựa chọn bán hàng riêng. SKU đã xuất hiện trong đơn cũ sẽ được ngừng bán khi xóa khỏi biểu mẫu.</p>
                    <div id="sku-variant-rows">
                    <?php foreach (($skuVariants ?? []) as $skuVariant): ?>
                        <div class="row g-2 mb-2 sku-variant-row"><input type="hidden" name="sku_variant_id[]" value="<?= (int)$skuVariant['id'] ?>">
                            <div class="col-md-2"><input class="form-control" name="sku_variant_sku[]" placeholder="SKU" value="<?= e($skuVariant['sku']) ?>" required></div>
                            <div class="col-md-3"><input class="form-control" name="sku_variant_name[]" placeholder="Tên biến thể" value="<?= e($skuVariant['variant_name']) ?>" required></div>
                            <div class="col-md-3"><input class="form-control" name="sku_variant_attributes[]" placeholder='JSON thuộc tính' value="<?= e($skuVariant['attributes_json'] ?? '') ?>"></div>
                            <div class="col-md-2"><input class="form-control" type="number" name="sku_variant_adjustment[]" placeholder="Chênh giá" value="<?= e($skuVariant['price_adjustment']) ?>"></div>
                            <div class="col-md-1"><input class="form-control" type="number" min="0" name="sku_variant_stock[]" placeholder="Tồn" value="<?= e($skuVariant['stock_quantity']) ?>" required></div>
                            <div class="col-md-1"><button type="button" class="btn btn-outline-danger" onclick="this.closest('.sku-variant-row').remove()">×</button></div>
                        </div>
                    <?php endforeach; ?>
                    </div>
                </div>
            </div>
            <div class="admin-card mb-4">
                <div class="admin-card-header">
                    <h5 class="admin-card-title"><i class="fas fa-info-circle text-primary"></i> Thông tin cơ bản</h5>
                </div>
                <div class="admin-card-body p-4">
                    <div class="row g-3">
                        <!-- Name -->
                        <div class="col-12">
                            <label class="form-label fw-semibold text-dark small" for="product_name">Tên sản phẩm <span class="text-danger">*</span></label>
                            <input type="text" id="product_name" name="name" class="form-control form-control-lg" placeholder="Ví dụ: iPhone 15 Pro Max 256GB" value="<?= e($product['name']) ?>" style="border-radius:10px;" required>
                        </div>

                        <!-- Code -->
                        <div class="col-md-6">
                            <label class="form-label fw-semibold text-dark small" for="product_code">Mã sản phẩm <span class="text-danger">*</span></label>
                            <input type="text" id="product_code" name="product_code" class="form-control" placeholder="Ví dụ: IP15PM-256" value="<?= e($product['product_code']) ?>" style="border-radius:8px;" required>
                        </div>

                        <!-- Stock -->
                        <div class="col-md-6">
                            <label class="form-label fw-semibold text-dark small" for="stock_quantity">Số lượng tồn kho</label>
                            <input type="number" id="stock_quantity" name="stock_quantity" class="form-control" placeholder="0" min="0" value="<?= e($product['stock_quantity']) ?>" style="border-radius:8px;">
                        </div>

                        <!-- Short Description -->
                        <div class="col-12">
                            <label class="form-label fw-semibold text-dark small" for="short_description">Mô tả ngắn (Hiển thị ở trang danh sách)</label>
                            <textarea id="short_description" name="short_description" class="form-control" rows="3" placeholder="Nhập tóm tắt nhanh về sản phẩm..." style="border-radius:8px;"><?= e($product['short_description'] ?? '') ?></textarea>
                        </div>

                        <!-- Description -->
                        <div class="col-12">
                            <label class="form-label fw-semibold text-dark small" for="description">Mô tả chi tiết sản phẩm</label>
                            <textarea id="description" name="description" class="form-control" rows="8" placeholder="Viết mô tả đầy đủ thông tin sản phẩm..." style="border-radius:8px;"><?= e($product['description'] ?? '') ?></textarea>
                        </div>

                    </div>
                </div>
            </div>

            <!-- Specs Card -->
            <div class="admin-card mb-4">
                <div class="admin-card-header d-flex justify-content-between align-items-center">
                    <h5 class="admin-card-title mb-0"><i class="fas fa-sliders-h text-primary"></i> Thông số kỹ thuật</h5>
                    <button type="button" class="btn btn-outline-danger btn-sm fw-semibold" style="border-radius:8px;" onclick="addSpec()">
                        <i class="fas fa-plus me-1"></i>Thêm thông số
                    </button>
                </div>
                <div class="admin-card-body p-4" id="specs-container">
                    <?php if (!empty($specs)): ?>
                        <?php foreach ($specs as $spec): ?>
                            <div class="spec-row">
                                <input type="text" name="spec_name[]" class="form-control" placeholder="Tên thông số (VD: CPU)" value="<?= e($spec['spec_name']) ?>">
                                <input type="text" name="spec_value[]" class="form-control" placeholder="Giá trị (VD: Apple A17 Pro)" value="<?= e($spec['spec_value']) ?>">
                                <button type="button" class="btn-remove-spec" onclick="this.parentElement.remove()"><i class="fas fa-times"></i></button>
                            </div>
                        <?php endforeach; ?>
                    <?php else: ?>
                        <!-- Sample row -->
                        <div class="spec-row">
                            <input type="text" name="spec_name[]" class="form-control" placeholder="Tên thông số (VD: CPU)">
                            <input type="text" name="spec_value[]" class="form-control" placeholder="Giá trị (VD: Apple A17 Pro)">
                            <button type="button" class="btn-remove-spec" onclick="this.parentElement.remove()"><i class="fas fa-times"></i></button>
                        </div>
                    <?php endif; ?>
                </div>
            </div>

            <!-- Packaging Card -->
            <div class="admin-card mb-4">
                <div class="admin-card-header">
                    <h5 class="admin-card-title"><i class="fas fa-box text-primary"></i> Thông tin đóng gói &amp; vận chuyển</h5>
                </div>
                <div class="admin-card-body p-4">
                    <p class="text-muted small mb-3">Thông số đóng gói dùng để tính phí vận chuyển GHN, không phải thông số kỹ thuật của điện thoại.</p>
                    <div class="row g-3">
                        <div class="col-12 col-sm-6 col-lg-3"><label class="form-label small" for="weight_gram">Trọng lượng (gram)</label><input type="number" step="0.01" min="0.01" id="weight_gram" name="weight_gram" class="form-control" value="<?= e($product['weight_gram'] ?? '') ?>"></div>
                        <div class="col-12 col-sm-6 col-lg-3"><label class="form-label small" for="length_cm">Chiều dài (cm)</label><input type="number" step="0.01" min="0.01" id="length_cm" name="length_cm" class="form-control" value="<?= e($product['length_cm'] ?? '') ?>"></div>
                        <div class="col-12 col-sm-6 col-lg-3"><label class="form-label small" for="width_cm">Chiều rộng (cm)</label><input type="number" step="0.01" min="0.01" id="width_cm" name="width_cm" class="form-control" value="<?= e($product['width_cm'] ?? '') ?>"></div>
                        <div class="col-12 col-sm-6 col-lg-3"><label class="form-label small" for="height_cm">Chiều cao (cm)</label><input type="number" step="0.01" min="0.01" id="height_cm" name="height_cm" class="form-control" value="<?= e($product['height_cm'] ?? '') ?>"></div>
                    </div>
                    <small class="text-muted d-block mt-2">Không thay đổi các trường này sẽ giữ nguyên dữ liệu hiện tại. Bao bì bổ sung: <?= e((string)PRODUCT_PACKAGING_WEIGHT_GRAM) ?> gram.</small>
                </div>
            </div>

                        <!-- Product capacity variants -->
            <?php
            $variants = !empty($product['variants_json']) ? json_decode($product['variants_json'], true) : [];
            $existingCapacities = $variants['capacities'] ?? [];
            $existingColors = $variants['colors'] ?? [];
            ?>
            <div class="admin-card mb-4">
                <div class="admin-card-header d-flex justify-content-between align-items-center">
                    <h5 class="admin-card-title mb-0"><i class="fas fa-cubes text-primary"></i> Phiên bản dung lượng sản phẩm</h5>
                </div>
                <div class="admin-card-body p-4">
                    <div class="mb-4 pb-3 border-bottom">
                        <div class="d-flex justify-content-between align-items-center mb-2">
                            <label class="form-label fw-bold text-dark small mb-0"><i class="fas fa-microchip me-1 text-danger"></i> Các phiên bản bộ nhớ / dung lượng</label>
                            <button type="button" class="btn btn-outline-primary btn-sm fw-semibold" onclick="addVariantCapacity()" style="border-radius:8px;"><i class="fas fa-plus me-1"></i>Thêm phiên bản</button>
                        </div>
                        <small class="text-muted d-block mb-3">Nhập tên phiên bản và số tiền chênh lệch cộng thêm so với giá bán gốc.</small>
                        <div id="variant-capacity-container">
                            <?php if (!empty($existingCapacities)): ?>
                                <?php foreach ($existingCapacities as $cap): ?>
                                    <div class="d-flex gap-2 mb-2 align-items-center variant-row">
                                        <input type="text" name="variant_capacity_name[]" class="form-control" placeholder="Tên phiên bản (VD: 256GB)" value="<?= e($cap['name']) ?>" style="border-radius:8px;">
                                        <input type="number" name="variant_capacity_diff[]" class="form-control" placeholder="Giá cộng thêm (₫)" value="<?= e($cap['diff'] ?? 0) ?>" style="border-radius:8px;">
                                        <button type="button" class="btn btn-outline-danger btn-sm" onclick="this.parentElement.remove()" style="border-radius:8px;"><i class="fas fa-trash-alt"></i></button>
                                    </div>
                                <?php endforeach; ?>
                            <?php endif; ?>
                        </div>
                    </div>
                </div>
            </div>
            <div class="admin-card mb-4">
                <div class="admin-card-header d-flex justify-content-between align-items-center">
                    <h5 class="admin-card-title mb-0"><i class="fas fa-palette text-primary"></i> Màu sắc và ảnh theo màu</h5>
                    <button type="button" class="btn btn-outline-primary btn-sm" onclick="addVariantColor()"><i class="fas fa-plus me-1"></i>Thêm màu</button>
                </div>
                <div class="admin-card-body p-4">
                    <small class="text-muted d-block mb-3">Mỗi màu cần một ảnh riêng. Người mua sẽ thấy ảnh tương ứng khi chọn màu.</small>
                    <div id="variant-color-container">
                        <?php foreach ($existingColors as $color): ?>
                            <div class="variant-color-row border rounded-3 p-3 mb-3">
                                <div class="row g-2 align-items-center">
                                    <div class="col-md-5"><label class="form-label small">Tên màu</label><input type="text" name="variant_color_name[]" class="form-control" value="<?= e($color['name'] ?? '') ?>" required></div>
                                    <div class="col-md-2"><label class="form-label small">Mã màu</label><input type="color" name="variant_color_hex[]" class="form-control form-control-color" value="<?= e($color['hex'] ?? '#777777') ?>"></div>
                                    <div class="col-md-4"><label class="form-label small">Ảnh màu</label><input type="file" name="variant_color_image[]" class="form-control variant-color-image-input" accept="image/jpeg,image/png,image/gif,image/webp"><input type="hidden" name="variant_color_existing_image[]" value="<?= e($color['image'] ?? '') ?>"></div>
                                    <div class="col-md-1"><button type="button" class="btn btn-outline-danger" onclick="this.closest('.variant-color-row').remove()" title="Xóa màu"><i class="fas fa-trash-alt"></i></button></div>
                                    <div class="col-12"><img class="variant-color-preview" src="<?= productImage($color['image'] ?? '') ?>" alt="Ảnh màu" style="width:80px;height:80px;object-fit:contain;border:1px solid #e2e8f0;border-radius:8px;padding:4px"></div>
                                </div>
                            </div>
                        <?php endforeach; ?>
                    </div>
                </div>
            </div>
        </div>
        <!-- Sidebar Form (Right) -->
        <div class="col-lg-4">
            <!-- Taxonomy Card -->
            <div class="admin-card mb-4">
                <div class="admin-card-header">
                    <h5 class="admin-card-title"><i class="fas fa-tag text-primary"></i> Phân loại & Tổ chức</h5>
                </div>
                <div class="admin-card-body p-4">
                    <div class="row g-3">
                        <!-- Category -->
                        <div class="col-12">
                            <label class="form-label fw-semibold text-dark small" for="category_id">Danh mục <span class="text-danger">*</span></label>
                            <select id="category_id" name="category_id" class="form-select" style="border-radius:8px;" required>
                                <option value="">-- Chọn danh mục --</option>
                                <?php foreach ($categories as $cat): ?>
                                    <option value="<?= $cat['id'] ?>" <?= $product['category_id'] == $cat['id'] ? 'selected' : '' ?>><?= e($cat['name']) ?></option>
                                <?php endforeach; ?>
                            </select>
                        </div>

                        <!-- Brand -->
                        <div class="col-12">
                            <label class="form-label fw-semibold text-dark small" for="brand_id">Thương hiệu <span class="text-danger">*</span></label>
                            <select id="brand_id" name="brand_id" class="form-select" style="border-radius:8px;" required>
                                <option value="">-- Chọn thương hiệu --</option>
                                <?php foreach ($brands as $br): ?>
                                    <option value="<?= $br['id'] ?>" <?= $product['brand_id'] == $br['id'] ? 'selected' : '' ?>><?= e($br['name']) ?></option>
                                <?php endforeach; ?>
                            </select>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Price Card -->
            <div class="admin-card mb-4">
                <div class="admin-card-header">
                    <h5 class="admin-card-title"><i class="fas fa-wallet text-primary"></i> Giá sản phẩm</h5>
                </div>
                <div class="admin-card-body p-4">
                    <div class="row g-3">
                        <!-- Price cost -->
                        <div class="col-12">
                            <label class="form-label fw-semibold text-dark small" for="price_cost">Giá nhập kho (₫)</label>
                            <input type="number" id="price_cost" name="price_cost" class="form-control" placeholder="0" min="0" value="<?= e($product['price_cost']) ?>" style="border-radius:8px;">
                        </div>

                        <!-- Price sale -->
                        <div class="col-12">
                            <label class="form-label fw-semibold text-dark small" for="price_sale">Giá bán niêm yết (₫) <span class="text-danger">*</span></label>
                            <input type="number" id="price_sale" name="price_sale" class="form-control" placeholder="0" min="0" value="<?= e($product['price_sale']) ?>" style="border-radius:8px;" required>
                        </div>

                        <!-- Price discount -->
                        <div class="col-12">
                            <label class="form-label fw-semibold text-dark small" for="price_discount">Giá khuyến mãi (₫)</label>
                            <input type="number" id="price_discount" name="price_discount" class="form-control" placeholder="Để trống nếu không giảm giá" min="0" value="<?= e($product['price_discount']) ?>" style="border-radius:8px;">
                        </div>
                    </div>
                </div>
            </div>

            <!-- Image Card -->
            <div class="admin-card mb-4">
                <div class="admin-card-header">
                    <h5 class="admin-card-title"><i class="fas fa-image text-primary"></i> Hình ảnh</h5>
                </div>
                <div class="admin-card-body p-4">
                    <!-- Main image preview -->
                    <label class="form-label fw-semibold text-dark small">Ảnh đại diện hiện tại</label>
                    <div class="image-preview-box">
                        <img id="main-preview" src="<?= productImage($product['main_image']) ?>" alt="Preview">
                    </div>
                    <!-- Main Image input -->
                    <div class="mb-3">
                        <label class="form-label fw-semibold text-dark small" for="main_image">Thay thế ảnh đại diện chính</label>
                        <input type="file" id="main_image" name="main_image" class="form-control" accept="image/*" onchange="previewImage(this, 'main-preview')">
                    </div>

                    <!-- Existing sub images -->
                    <div class="mb-3">
                        <label class="form-label fw-semibold text-dark small">Ảnh chi tiết phụ hiện tại</label>
                        <?php if (empty($images)): ?>
                            <p class="text-muted small mb-0">Không có ảnh phụ.</p>
                        <?php else: ?>
                            <div class="sub-images-grid">
                                <?php foreach ($images as $img): ?>
                                    <div class="sub-image-item">
                                        <img src="<?= productImage($img['image_path']) ?>" alt="Sub image">
                                        <button type="button" class="sub-image-delete" onclick="removeSubImage(<?= $img['id'] ?>, this)">
                                            <i class="fas fa-times"></i>
                                        </button>
                                    </div>
                                <?php endforeach; ?>
                            </div>
                        <?php endif; ?>
                    </div>

                    <!-- Sub Images input -->
                    <div>
                        <label class="form-label fw-semibold text-dark small" for="sub_images">Tải lên thêm ảnh phụ</label>
                        <input type="file" id="sub_images" name="sub_images[]" class="form-control" accept="image/*" multiple>
                        <div id="sub-image-upload-status" class="small text-muted mt-2" aria-live="polite"></div>
                        <div id="sub-image-upload-preview" class="sub-images-grid mt-2"></div>
                    </div>
                </div>
            </div>

            <!-- Settings Card -->
            <div class="admin-card mb-4">
                <div class="admin-card-header">
                    <h5 class="admin-card-title"><i class="fas fa-cog text-primary"></i> Thiết lập & Đăng bán</h5>
                </div>
                <div class="admin-card-body p-4">
                    <!-- Status -->
                    <div class="mb-3">
                        <label class="form-label fw-semibold text-dark small" for="status_select">Trạng thái bán</label>
                        <select id="status_select" name="status" class="form-select" style="border-radius:8px;">
                            <option value="active" <?= $product['status'] === 'active' ? 'selected' : '' ?>>Kích hoạt (Hiển thị)</option>
                            <option value="inactive" <?= $product['status'] === 'inactive' ? 'selected' : '' ?>>Nháp (Tạm ẩn)</option>
                        </select>
                    </div>

                    <!-- Featured checkbox -->
                    <div class="form-check form-switch mb-2">
                        <input class="form-check-input" type="checkbox" id="is_featured" name="is_featured" value="1" <?= $product['is_featured'] ? 'checked' : '' ?>>
                        <label class="form-check-label text-dark small fw-semibold" for="is_featured" style="cursor:pointer;">Sản phẩm nổi bật</label>
                    </div>

                    <!-- Hot Deal checkbox -->
                    <div class="form-check form-switch mb-2">
                        <input class="form-check-input" type="checkbox" id="is_hot_deal" name="is_hot_deal" value="1" <?= !empty($product['is_hot_deal']) ? 'checked' : '' ?>>
                        <label class="form-check-label text-dark small fw-semibold" for="is_hot_deal" style="cursor:pointer;">Hot Deal / Flash Sale hôm nay</label>
                    </div>

                    <!-- Best Selling checkbox -->
                    <div class="form-check form-switch mb-2">
                        <input class="form-check-input" type="checkbox" id="is_best_selling" name="is_best_selling" value="1" <?= !empty($product['is_best_selling']) ? 'checked' : '' ?>>
                        <label class="form-check-label text-dark small fw-semibold" for="is_best_selling" style="cursor:pointer;">Bán chạy nhất</label>
                    </div>

                    <!-- Newest checkbox -->
                    <div class="form-check form-switch mb-4">
                        <input class="form-check-input" type="checkbox" id="is_newest" name="is_newest" value="1" <?= !empty($product['is_newest']) ? 'checked' : '' ?>>
                        <label class="form-check-label text-dark small fw-semibold" for="is_newest" style="cursor:pointer;">Sản phẩm mới nhất</label>
                    </div>

                    <button type="submit" class="btn btn-danger w-100 py-2.5 fw-bold" style="border-radius:10px; background:var(--admin-primary,#E53935); border:none;">
                        <i class="fas fa-save me-1"></i>Lưu các cập nhật
                    </button>
                </div>
            </div>
        </div>
    </div>
</form>

<script>
function removeSubImage(imgId, element) {
    if (confirm('Bạn có chắc muốn xóa ảnh phụ này?\nHành động này không thể hoàn tác.')) {
        fetch('<?= url("admin/products/deleteImage/") ?>' + imgId, {
            method: 'POST',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
            body: 'csrf_token=' + encodeURIComponent(document.querySelector('meta[name="csrf-token"]')?.content || '')
        })
        .then(res => res.json())
        .then(data => {
            if (data.success) {
                element.closest('.sub-image-item').remove();
                showToast('Đã xóa ảnh phụ thành công!');
            } else {
                showToast('Xóa ảnh phụ thất bại!', 'error');
            }
        })
        .catch(err => {
            showToast('Lỗi kết nối hệ thống!', 'error');
        });
    }
}

document.getElementById('sub_images')?.addEventListener('change', function () {
    const preview = document.getElementById('sub-image-upload-preview');
    const status = document.getElementById('sub-image-upload-status');
    if (!preview || !status) return;
    preview.replaceChildren();

    const files = Array.from(this.files || []);
    if (!files.length) {
        status.textContent = '';
        return;
    }

    status.textContent = `${files.length} ảnh đã chọn. Nhấn “Lưu các cập nhật” để tải ảnh lên sản phẩm.`;
    files.forEach(file => {
        if (!file.type.startsWith('image/')) return;
        const item = document.createElement('div');
        item.className = 'sub-image-item';
        const image = document.createElement('img');
        image.src = URL.createObjectURL(file);
        image.alt = file.name;
        item.appendChild(image);
        preview.appendChild(item);
    });
});
</script>

<?php require_once __DIR__ . '/../layouts/footer.php'; ?>
