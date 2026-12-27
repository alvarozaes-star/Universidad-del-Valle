-- Datos iniciales mínimos (se complementan automáticamente en crear_bd.py hasta >= 50 clientes)
INSERT OR IGNORE INTO clientes (documento, apellidos, nombres, correo) VALUES
('10010001', 'Zamora Pulido', 'Álvaro Esteban', 'alvaro.zamora@correounivalle.edu.co'),
('10010002', 'Hernández Padilla', 'María del Carmen', 'maria.hernandez@correo.co'),
('10010003', 'Sánchez Ríos', 'Juan Salazar', 'juan.salazar@correounivalle.edu.co');

INSERT OR IGNORE INTO cuentas (numero_cuenta, cliente_id, tipo, saldo) VALUES
('AH-100001', 1, 'AHORROS', 2450000.0),
('CC-200001', 1, 'CORRIENTE', 850000.0),
('AH-100002', 2, 'AHORROS', 5120000.0),
('AH-100003', 3, 'CORRIENTE', 1340000.0);