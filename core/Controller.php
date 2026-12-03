<?php
require_once __DIR__ . '/../app/Helpers/Helper.php';

/**
 * Base Controller - Lớp cơ sở cho tất cả Controllers
 */

class Controller {
    /** @var Database */
    protected $db;
    /** @var array */
    protected $data = [];
    
    public function __construct() {
        $this->db = new Database();
    }
    
    /**
     * Render view
     * @param string $view
     * @param array $data
     * @return void
     */
    public function view($view, $data = []) {
        // Ghi log truy cập
        $this->logPageView($_SERVER['REQUEST_URI']);
        
        extract($data);
        
        // Kiểm tra view file
        $relativeView = str_replace('.', '/', $view) . '.php';
        $viewPath = __DIR__ . '/../app/Views/' . $relativeView;
        
        if (!file_exists($viewPath)) {
            if (file_exists(__DIR__ . '/../app/views/' . $relativeView)) {
                $viewPath = __DIR__ . '/../app/views/' . $relativeView;
            } elseif (file_exists(__DIR__ . '/../Views/' . $relativeView)) {
                $viewPath = __DIR__ . '/../Views/' . $relativeView;
            } elseif (file_exists(__DIR__ . '/../views/' . $relativeView)) {
                $viewPath = __DIR__ . '/../views/' . $relativeView;
            } else {
                die("View file not found: $viewPath");
            }
        }
        
        require_once $viewPath;
    }
    
    /**
     * Kiểm tra quyền truy cập
     */
    public function requireAuth() {
        if (!$this->isLoggedIn()) {
            header('Location: ' . APP_URL . '/auth/login');
            exit;
        }

        if (!empty($_SESSION['device_account_type'])) {
            require_once __DIR__ . '/../app/Services/LoginDeviceSecurity.php';
            $security = new LoginDeviceSecurity($this->db);
            if (!$security->isSessionActive($this->getUserId(), $_SESSION['device_account_type'], session_id())) {
                $_SESSION = [];
                if (ini_get('session.use_cookies')) {
                    $params = session_get_cookie_params();
                    setcookie(session_name(), '', time() - 42000, $params['path'], $params['domain'], $params['secure'], $params['httponly']);
                }
                session_destroy();
                header('Location: ' . APP_URL . '/auth/login');
                exit;
            }
        } else {
            header('Location: ' . APP_URL . '/auth/logout');
            exit;
        }
    }
    
    /**
     * Kiểm tra quyền admin
     */
    public function requireAdmin() {
        $this->requireAuth();

        if ($this->getRole() !== ROLE_ADMIN) {
            $this->renderAccessDenied('Khu vực dành cho quản trị viên', 'Tài khoản của bạn chưa được cấp quyền truy cập trang này.');
        }
    }
    
    /**
     * Kiểm tra quyền staff
     */
    public function requireStaff() {
        $this->requireAuth();

        if (!in_array($this->getRole(), [ROLE_ADMIN, ROLE_STAFF])) {
            $this->renderAccessDenied('Bạn không có quyền truy cập', 'Trang này chỉ dành cho nhân viên và quản trị viên của cửa hàng.');
        }
    }

    /**
     * Render a friendly 403 page instead of exposing a raw server message.
     */
    protected function renderAccessDenied($title, $message) {
        http_response_code(403);
        $safeTitle = htmlspecialchars($title, ENT_QUOTES, 'UTF-8');
        $safeMessage = htmlspecialchars($message, ENT_QUOTES, 'UTF-8');
        $dashboardUrl = htmlspecialchars(defined('APP_URL') ? APP_URL . '/admin' : '/', ENT_QUOTES, 'UTF-8');
        $homeUrl = htmlspecialchars(defined('APP_URL') ? APP_URL : '/', ENT_QUOTES, 'UTF-8');
        $userName = htmlspecialchars((string)($_SESSION['full_name'] ?? $_SESSION['name'] ?? 'Tài khoản'), ENT_QUOTES, 'UTF-8');

        echo <<<HTML
<!doctype html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Không có quyền truy cập | Vũ Huân Shop</title>
    <style>
        :root { color-scheme: light; font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }
        * { box-sizing: border-box; }
        body { margin: 0; min-height: 100vh; display: grid; place-items: center; padding: 24px; color: #172033; background: linear-gradient(135deg, #f7f9fc, #eef2f8); }
        .card { width: min(620px, 100%); overflow: hidden; border: 1px solid #e4e9f1; border-radius: 24px; background: rgba(255,255,255,.96); box-shadow: 0 24px 70px rgba(30, 42, 66, .14); }
        .top { height: 10px; background: linear-gradient(90deg, #e53935, #ff7043); }
        .content { padding: 48px 42px 40px; text-align: center; }
        .icon { width: 78px; height: 78px; display: grid; place-items: center; margin: 0 auto 24px; border-radius: 24px; color: #e53935; background: #fff0ef; font-size: 38px; font-weight: 800; }
        .code { margin: 0 0 8px; color: #e53935; font-size: 13px; font-weight: 800; letter-spacing: .14em; text-transform: uppercase; }
        h1 { margin: 0; font-size: clamp(24px, 4vw, 34px); line-height: 1.2; }
        p { margin: 14px auto 0; max-width: 460px; color: #687386; font-size: 15px; line-height: 1.7; }
        .user { display: inline-flex; gap: 8px; align-items: center; margin-top: 22px; padding: 9px 14px; border-radius: 999px; color: #536078; background: #f4f6fa; font-size: 13px; }
        .actions { display: flex; justify-content: center; gap: 12px; flex-wrap: wrap; margin-top: 30px; }
        a { padding: 12px 19px; border-radius: 11px; color: #fff; background: #e53935; font-size: 14px; font-weight: 700; text-decoration: none; transition: transform .2s, box-shadow .2s; }
        a:hover { color: #fff; transform: translateY(-2px); box-shadow: 0 8px 18px rgba(229,57,53,.24); }
        a.secondary { color: #4d5a70; background: #eef1f6; }
        a.secondary:hover { color: #263247; box-shadow: none; }
        .footer { padding: 16px 24px; border-top: 1px solid #edf0f5; color: #9aa3b2; text-align: center; font-size: 12px; }
        @media (max-width: 480px) { .content { padding: 38px 24px 30px; } a { width: 100%; } }
    </style>
</head>
<body>
    <main class="card">
        <div class="top"></div>
        <section class="content">
            <div class="icon">!</div>
            <div class="code">Error 403</div>
            <h1>{$safeTitle}</h1>
            <p>{$safeMessage}</p>
            <div class="user">Đang đăng nhập với tài khoản <strong>{$userName}</strong></div>
            <div class="actions">
                <a href="{$dashboardUrl}">Về trang quản trị</a>
                <a class="secondary" href="{$homeUrl}">Về trang chủ</a>
            </div>
        </section>
        <footer class="footer">Nếu bạn cần quyền truy cập, hãy liên hệ quản trị viên cửa hàng.</footer>
    </main>
</body>
</html>
HTML;
        exit;
    }
    
    /**
     * Kiểm tra đăng nhập
     */
    public function isLoggedIn() {
        return isset($_SESSION['user_id']) && !empty($_SESSION['user_id']);
    }
    
    /**
     * Lấy ID người dùng
     */
    public function getUserId() {
        return $_SESSION['user_id'] ?? null;
    }
    
    /**
     * Lấy role người dùng
     */
    public function getRole() {
        return $_SESSION['role'] ?? ROLE_GUEST;
    }
    
    /**
     * Lấy thông tin người dùng
     */
    public function getUser() {
        return $_SESSION['user'] ?? null;
    }
    
    /**
     * Ghi log trang view
     */
    public function logPageView($page) {
        // Implement page view logging
    }
    
    /**
     * Chuyển hướng
     * @param string $url
     * @return void
     */
    public function redirect($url) {
        header('Location: ' . $url);
        exit;
    }
    
    /**
     * Trả về JSON response
     * @param mixed $data
     * @param int $code
     * @return void
     */
    public function json($data, $code = 200) {
        http_response_code($code);
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode($data);
        exit;
    }
    
    /**
     * Lấy POST/GET/JSON data an toàn
     * Hỗ trợ cả application/json (AJAX fetch) và form POST thông thường
     */
    public function getInput($key = null, $default = null) {
        // Đọc JSON body nếu Content-Type là application/json
        static $jsonBody = null;
        if ($jsonBody === null) {
            $contentType = $_SERVER['CONTENT_TYPE'] ?? '';
            if (strpos($contentType, 'application/json') !== false) {
                $raw = file_get_contents('php://input');
                $decoded = json_decode($raw, true);
                $jsonBody = is_array($decoded) ? $decoded : [];
            } else {
                $jsonBody = [];
            }
        }

        if ($key === null) {
            return array_merge($_GET, $_POST, $jsonBody);
        }
        return $_POST[$key] ?? $_GET[$key] ?? $jsonBody[$key] ?? $default;
    }
    
    /**
     * Kiểm tra CSRF token
     */
    public function validateCsrf() {
        $submittedToken = $this->getInput('csrf_token', '');
        $sessionToken = $_SESSION['csrf_token'] ?? '';
        $cookieToken = (string)($_COOKIE['csrf_token'] ?? '');

        // A session can be recreated by shared hosting while the CSRF cookie
        // remains valid. Restore the session only after matching the submitted
        // token, never from the cookie alone.
        if ($cookieToken !== '' && is_string($submittedToken) && hash_equals($cookieToken, $submittedToken)) {
            $sessionToken = $cookieToken;
            $_SESSION['csrf_token'] = $sessionToken;
        }
        if (!is_string($submittedToken) || $submittedToken === '' || !is_string($sessionToken) || $sessionToken === '' || !hash_equals($sessionToken, $submittedToken)) {
            http_response_code(403);
            $accept = $_SERVER['HTTP_ACCEPT'] ?? '';
            $xhr = $_SERVER['HTTP_X_REQUESTED_WITH'] ?? '';
            if (strpos($accept, 'application/json') !== false || strtolower($xhr) === 'xmlhttprequest') {
                header('Content-Type: application/json; charset=utf-8');
                echo json_encode(['success' => false, 'code' => 'CSRF_INVALID', 'message' => 'Yêu cầu bảo mật không hợp lệ. Vui lòng tải lại trang và thử lại.']);
                exit;
            }
            die('CSRF token validation failed');
        }
    }
    
    /**
     * Tạo CSRF token
     */
    public function generateCsrfToken() {
        if (empty($_SESSION['csrf_token'])) {
            $_SESSION['csrf_token'] = bin2hex(random_bytes(32));
        }
        return $_SESSION['csrf_token'];
    }
}
