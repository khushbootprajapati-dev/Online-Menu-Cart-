<?php
declare(strict_types=1);

// Set these values in your PHP hosting control panel, or fill the fallback values below.
// Never commit real database passwords or admin passwords to GitHub.
function env_value(string $key, string $fallback = ''): string {
    $value = getenv($key);
    return ($value === false || $value === '') ? $fallback : $value;
}
const DORA_DB_HOST_FALLBACK = 'localhost';
const DORA_DB_NAME_FALLBACK = 'dora_restaurant';
const DORA_DB_USER_FALLBACK = 'YOUR_MYSQL_USERNAME';
const DORA_DB_PASS_FALLBACK = 'YOUR_MYSQL_PASSWORD';

function dora_db(): PDO {
    static $pdo = null;
    if ($pdo instanceof PDO) return $pdo;
    $host = env_value('DORA_DB_HOST', DORA_DB_HOST_FALLBACK);
    $name = env_value('DORA_DB_NAME', DORA_DB_NAME_FALLBACK);
    $user = env_value('DORA_DB_USER', DORA_DB_USER_FALLBACK);
    $pass = env_value('DORA_DB_PASS', DORA_DB_PASS_FALLBACK);
    $pdo = new PDO("mysql:host={$host};dbname={$name};charset=utf8mb4", $user, $pass, [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        PDO::ATTR_EMULATE_PREPARES => false,
    ]);
    return $pdo;
}

function dora_json(array $data, int $status = 200): never {
    http_response_code($status);
    header('Content-Type: application/json; charset=utf-8');
    echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

function dora_cors(): void {
    $allowed = env_value('DORA_FRONTEND_ORIGIN', 'https://khushbootprajapati-dev.github.io');
    $origin = $_SERVER['HTTP_ORIGIN'] ?? '';
    if ($origin !== '' && hash_equals($allowed, $origin)) {
        header("Access-Control-Allow-Origin: {$origin}");
        header('Vary: Origin');
        header('Access-Control-Allow-Headers: Content-Type');
        header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
    }
    if (($_SERVER['REQUEST_METHOD'] ?? '') === 'OPTIONS') {
        http_response_code(204);
        exit;
    }
}

function dora_admin_password(): string {
    return env_value('DORA_ADMIN_PASSWORD');
}
