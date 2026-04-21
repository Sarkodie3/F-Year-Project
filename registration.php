<?php
header("Content-Type: application/json");

// Get JSON input
$data = json_decode(file_get_contents("php://input"), true);
$password = password_hash($data['password'], PASSWORD_BCRYPT)

try {
    // Connect to SQLite database
    $conn = new PDO("sqlite:users.db");
    $conn->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

    // Prepare SQL statement
    $stmt = $conn->prepare("
        INSERT INTO users (first_name, last_name, phone, email, gender, password)
        VALUES (:first_name, :last_name, :phone, :email, :gender, :password)
    ");

    // Execute with data
    $stmt->execute([
        $data['first_name'],
        $data['last_name'],
        $data['phone'],
        $data['email'],
        $data['gender'],
        $password
    ]);

    // Success response
    echo json_encode(["message" => "Registration successful"]);

} catch (PDOException $e) {
    // Error response
    echo json_encode(["message" => "Registration failed", "error" => $e->getMessage()]);
}
?>