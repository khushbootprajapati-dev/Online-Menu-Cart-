<?php
declare(strict_types=1);
require_once __DIR__ . '/config.php';
dora_cors();

try {
    $pdo = dora_db();
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        $body = json_decode(file_get_contents('php://input'), true);
        if (!is_array($body)) dora_json(['error' => 'Invalid JSON request.'], 400);
        $tableNo = filter_var($body['table_no'] ?? null, FILTER_VALIDATE_INT);
        $name = trim((string)($body['customer_name'] ?? ''));
        $phone = trim((string)($body['phone'] ?? ''));
        $items = $body['items'] ?? [];
        if (!$tableNo || $tableNo < 1 || $tableNo > 10) dora_json(['error' => 'Please select a valid table (1–10).'], 422);
        if ($name === '' || mb_strlen($name) > 100) dora_json(['error' => 'Please enter your name.'], 422);
        if (!preg_match('/^[0-9+() -]{8,25}$/', $phone)) dora_json(['error' => 'Please enter a valid phone number.'], 422);
        if (!is_array($items) || count($items) < 1 || count($items) > 50) dora_json(['error' => 'Your cart is empty or too large.'], 422);

        $tableStmt = $pdo->prepare("SELECT id FROM restaurant_tables WHERE table_number = ? LIMIT 1");
        $tableStmt->execute([$tableNo]);
        $table = $tableStmt->fetch();
        if (!$table) dora_json(['error' => 'Table not found.'], 404);

        $ids = []; $quantities = [];
        foreach ($items as $item) {
            $id = filter_var($item['id'] ?? null, FILTER_VALIDATE_INT);
            $qty = filter_var($item['qty'] ?? null, FILTER_VALIDATE_INT);
            if (!$id || !$qty || $qty < 1 || $qty > 25) dora_json(['error' => 'Invalid cart item or quantity.'], 422);
            $ids[] = $id; $quantities[$id] = ($quantities[$id] ?? 0) + $qty;
        }
        $ids = array_values(array_unique($ids));
        $marks = implode(',', array_fill(0, count($ids), '?'));
        $foodStmt = $pdo->prepare("SELECT id,name,price FROM food_items WHERE is_available=1 AND id IN ({$marks})");
        $foodStmt->execute($ids);
        $foodRows = $foodStmt->fetchAll();
        if (count($foodRows) !== count($ids)) dora_json(['error' => 'One or more dishes are unavailable. Please refresh the menu.'], 422);

        $pdo->beginTransaction();
        $subtotal = 0.0;
        foreach ($foodRows as $food) $subtotal += (float)$food['price'] * $quantities[(int)$food['id']];
        $tax = 0.0;
        $total = $subtotal + $tax;
        $insert = $pdo->prepare("INSERT INTO orders (table_id,customer_name,phone,subtotal,tax,total,payment_method) VALUES (?,?,?,?,?,?,?)");
        $insert->execute([(int)$table['id'],$name,$phone,$subtotal,$tax,$total,'Cash at counter']);
        $orderId = (int)$pdo->lastInsertId();
        $detail = $pdo->prepare("INSERT INTO order_details (order_id,food_item_id,item_name,unit_price,quantity,line_total) VALUES (?,?,?,?,?,?)");
        foreach ($foodRows as $food) {
            $id = (int)$food['id']; $qty = $quantities[$id]; $price = (float)$food['price'];
            $detail->execute([$orderId,$id,$food['name'],$price,$qty,$price*$qty]);
        }
        $pdo->commit();
        dora_json(['id'=>$orderId,'table_no'=>$tableNo,'status'=>'Received','total'=>round($total,2)], 201);
    }

    if ($_SERVER['REQUEST_METHOD'] === 'GET') {
        $id = filter_var($_GET['id'] ?? null, FILTER_VALIDATE_INT);
        if (!$id) dora_json(['error'=>'Provide a valid order id.'], 400);
        $stmt = $pdo->prepare("SELECT o.id,t.table_number AS table_no,o.customer_name,o.status,o.subtotal,o.tax,o.total,o.created_at FROM orders o JOIN restaurant_tables t ON t.id=o.table_id WHERE o.id=?");
        $stmt->execute([$id]); $order = $stmt->fetch();
        if (!$order) dora_json(['error'=>'Order not found.'], 404);
        $itemsStmt = $pdo->prepare("SELECT item_name AS name,quantity AS qty,unit_price AS price,line_total FROM order_details WHERE order_id=?");
        $itemsStmt->execute([$id]); $order['items'] = $itemsStmt->fetchAll();
        dora_json($order);
    }
    header('Allow: GET, POST, OPTIONS');
    dora_json(['error'=>'Method not allowed.'], 405);
} catch (Throwable $e) {
    if (isset($pdo) && $pdo->inTransaction()) $pdo->rollBack();
    error_log('DORA API: '.$e->getMessage());
    dora_json(['error'=>'Server/database error. Check the PHP hosting error log and database settings.'], 500);
}
