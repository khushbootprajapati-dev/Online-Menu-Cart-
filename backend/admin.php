<?php
declare(strict_types=1);
require_once __DIR__ . '/config.php';
session_name('DORA_ADMIN');
session_set_cookie_params(['httponly'=>true,'secure'=>!empty($_SERVER['HTTPS']),'samesite'=>'Strict']);
session_start();
function h(string $s): string { return htmlspecialchars($s, ENT_QUOTES, 'UTF-8'); }
$pdo = null; $error = '';
try { $pdo = dora_db(); } catch (Throwable $e) { error_log('DORA admin DB: '.$e->getMessage()); $error = 'Database connection failed. Check backend/config.php.'; }

if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['login'])) {
    $expected = dora_admin_password();
    if ($expected !== '' && hash_equals($expected, (string)($_POST['password'] ?? ''))) {
        session_regenerate_id(true); $_SESSION['dora_admin'] = true;
        header('Location: admin.php'); exit;
    }
    $error = 'Incorrect admin password. Set DORA_ADMIN_PASSWORD in hosting settings.';
}
if (isset($_POST['logout'])) { $_SESSION = []; session_destroy(); header('Location: admin.php'); exit; }
if (isset($_POST['update_status']) && !empty($_SESSION['dora_admin']) && $pdo) {
    $id = filter_var($_POST['order_id'] ?? null, FILTER_VALIDATE_INT);
    $status = (string)($_POST['status'] ?? '');
    if ($id && in_array($status, ['Received','Preparing','Ready','Served','Cancelled'], true)) {
        $stmt = $pdo->prepare('UPDATE orders SET status=? WHERE id=?'); $stmt->execute([$status,$id]);
    }
    header('Location: admin.php'); exit;
}
$orders = [];
if (!empty($_SESSION['dora_admin']) && $pdo) {
    $stmt = $pdo->query("SELECT o.id,o.customer_name,o.phone,o.status,o.total,o.created_at,t.table_number FROM orders o JOIN restaurant_tables t ON t.id=o.table_id ORDER BY o.created_at DESC LIMIT 200");
    $orders = $stmt->fetchAll();
}
?><!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>DORA Admin Dashboard</title><style>
:root{color-scheme:dark;--bg:#101512;--panel:#171c18;--line:#303a33;--gold:#e9b76b;--text:#f6f2e9;--muted:#a4aaa3}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:15px Arial,sans-serif}.top{padding:22px 5%;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;align-items:center}.top strong{font-size:22px;letter-spacing:3px}.wrap{max-width:1100px;margin:35px auto;padding:0 18px}.panel,.order{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:20px;margin-bottom:16px}.login{max-width:420px;margin:70px auto}.muted{color:var(--muted)}input,select,button{padding:11px;border-radius:7px;border:1px solid var(--line);background:#202721;color:var(--text)}button{cursor:pointer;background:var(--gold);color:#17130d;font-weight:bold;border:0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}.row{display:flex;gap:12px;align-items:center;flex-wrap:wrap}.order h3{margin:0}.items{color:var(--muted);line-height:1.8}.error{color:#ff887d}@media(max-width:600px){.top{padding:16px}.wrap{margin:18px auto}}
</style></head><body><header class="top"><strong>DORA · ADMIN</strong><span>Smart Restaurant</span></header><main class="wrap">
<?php if (empty($_SESSION['dora_admin'])): ?>
<section class="panel login"><h1>Admin login</h1><p class="muted">Sign in to view incoming restaurant orders.</p><?php if($error!==''): ?><p class="error"><?=h($error)?></p><?php endif; ?><form method="post"><label for="password">Admin password</label><p><input id="password" name="password" type="password" required style="width:100%"></p><button name="login" value="1">Sign in</button></form></section>
<?php else: ?>
<div class="row" style="justify-content:space-between"><div><h1>Incoming orders</h1><p class="muted">Latest 200 orders · Automatically refreshes every 20 seconds</p></div><form method="post"><button name="logout" value="1">Log out</button></form></div>
<?php if($error!==''): ?><p class="error"><?=h($error)?></p><?php endif; ?>
<?php if(!$orders): ?><section class="panel">No orders yet. New customer orders will appear here.</section><?php endif; ?>
<?php foreach($orders as $o): $q=$pdo->prepare('SELECT item_name,quantity,unit_price,line_total FROM order_details WHERE order_id=?');$q->execute([$o['id']]);$items=$q->fetchAll(); ?>
<article class="order"><div class="row" style="justify-content:space-between"><h3>Order #<?=h((string)$o['id'])?> · Table <?=h((string)$o['table_number'])?></h3><strong>₹<?=number_format((float)$o['total'],2)?></strong></div><p><?=h($o['customer_name'])?> · <?=h($o['phone'])?> · <?=h($o['created_at'])?></p><p class="items"><?php foreach($items as $it): ?><?=h($it['item_name'])?> × <?=h((string)$it['quantity'])?> — ₹<?=number_format((float)$it['line_total'],2)?><br><?php endforeach; ?></p><form method="post" class="row"><input type="hidden" name="order_id" value="<?=h((string)$o['id'])?>"><select name="status"><?php foreach(['Received','Preparing','Ready','Served','Cancelled'] as $s): ?><option <?= $o['status']===$s?'selected':'' ?>><?=h($s)?></option><?php endforeach; ?></select><button name="update_status" value="1">Update status</button><span class="muted">Current: <?=h($o['status'])?></span></form></article>
<?php endforeach; ?>
<?php endif; ?></main><?php if (!empty($_SESSION['dora_admin'])): ?><script>setTimeout(function(){window.location.reload();},20000);</script><?php endif; ?></body></html>
