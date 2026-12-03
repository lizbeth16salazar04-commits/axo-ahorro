-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 01-12-2026 a las 06:00:42
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `axoahorro_db`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `ahorros_hormiga`
--

CREATE TABLE `ahorros_hormiga` (
  `id_ahorro` int(11) NOT NULL,
  `id_usuario` int(11) NOT NULL,
  `id_meta` int(11) NOT NULL,
  `id_categoria` int(11) DEFAULT NULL,
  `concepto` varchar(120) NOT NULL,
  `monto` decimal(10,2) NOT NULL,
  `confirmado` tinyint(1) NOT NULL DEFAULT 1,
  `fecha_registro` datetime NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `ahorros_hormiga`
--

INSERT INTO `ahorros_hormiga` (`id_ahorro`, `id_usuario`, `id_meta`, `id_categoria`, `concepto`, `monto`, `confirmado`, `fecha_registro`) VALUES
(1, 1, 1, 1, 'Evité café de la tarde', 45.00, 1, '2026-11-30 15:26:45'),
(2, 1, 1, 2, 'Evité dona glaseada', 35.00, 1, '2026-11-30 15:26:45'),
(3, 1, 1, 3, 'Sin envío de comida', 40.00, 1, '2026-11-30 15:26:45'),
(4, 1, 1, 4, 'Evité snack en camino', 25.00, 1, '2026-11-30 15:26:45'),
(5, 1, 1, NULL, 'dulces', 20.00, 1, '2026-11-30 15:46:56'),
(6, 1, 1, NULL, 'Depósito hoy', 500.00, 1, '2026-11-30 17:31:39');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `categorias_antojo`
--

CREATE TABLE `categorias_antojo` (
  `id_categoria` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `emoji` varchar(15) NOT NULL,
  `monto_sugerido` decimal(10,2) NOT NULL DEFAULT 25.00,
  `color_badge` varchar(15) NOT NULL DEFAULT '#10B981'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `categorias_antojo`
--

INSERT INTO `categorias_antojo` (`id_categoria`, `nombre`, `emoji`, `monto_sugerido`, `color_badge`) VALUES
(1, 'Café', '☕', 45.00, '#10B981'),
(2, 'Postre', '🍩', 35.00, '#FF6B8B'),
(3, 'Envío a domicilio', '🛵', 40.00, '#6366F1'),
(4, 'Snack', '🍿', 25.00, '#059669'),
(5, 'Botana', '🌮', 30.00, '#F59E0B');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `logros`
--

CREATE TABLE `logros` (
  `id_logro` int(11) NOT NULL,
  `titulo` varchar(100) NOT NULL,
  `descripcion` varchar(200) NOT NULL,
  `icono` varchar(15) NOT NULL DEFAULT '?',
  `ahorros_requeridos` int(11) NOT NULL DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `logros`
--

INSERT INTO `logros` (`id_logro`, `titulo`, `descripcion`, `icono`, `ahorros_requeridos`) VALUES
(1, 'Primer Paso', 'Registra tu primer ahorro hormiga evitado.', '🌱', 1),
(2, 'Cazadora de Antojos', 'Acumula 5 ahorros hormiga registrados.', '🎯', 5),
(3, 'Racha Imparable', 'Alcanza una racha constante de ahorro.', '🔥', 3),
(4, 'Maestro del Ajolote', 'Llega a 10 ahorros hormiga y sube de nivel.', '🦎', 10);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `mascotas`
--

CREATE TABLE `mascotas` (
  `id_mascota` int(11) NOT NULL,
  `id_usuario` int(11) NOT NULL,
  `nombre_mascota` varchar(60) NOT NULL DEFAULT 'Axo',
  `tema_color` varchar(30) NOT NULL DEFAULT 'rosa_clasico',
  `color_cuerpo` varchar(15) NOT NULL DEFAULT '#FF7AA2',
  `color_branquias` varchar(15) NOT NULL DEFAULT '#FF477E',
  `color_mejillas` varchar(15) NOT NULL DEFAULT '#FFB3C6',
  `estado_animo` varchar(30) NOT NULL DEFAULT 'feliz',
  `nivel` int(11) NOT NULL DEFAULT 1,
  `experiencia` int(11) NOT NULL DEFAULT 0,
  `actualizado_en` datetime NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `mascotas`
--

INSERT INTO `mascotas` (`id_mascota`, `id_usuario`, `nombre_mascota`, `tema_color`, `color_cuerpo`, `color_branquias`, `color_mejillas`, `estado_animo`, `nivel`, `experiencia`, `actualizado_en`) VALUES
(1, 1, 'Axo', 'rosa_clasico', '#FF7AA2', '#FF477E', '#FFB3C6', 'celebrando', 3, 180, '2026-11-30 17:31:40');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `metas`
--

CREATE TABLE `metas` (
  `id_meta` int(11) NOT NULL,
  `id_usuario` int(11) NOT NULL,
  `titulo` varchar(120) NOT NULL,
  `monto_objetivo` decimal(10,2) NOT NULL,
  `monto_actual` decimal(10,2) NOT NULL DEFAULT 0.00,
  `icono` varchar(20) NOT NULL DEFAULT '?️',
  `estado` varchar(20) NOT NULL DEFAULT 'activa',
  `creada_en` datetime NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `metas`
--

INSERT INTO `metas` (`id_meta`, `id_usuario`, `titulo`, `monto_objetivo`, `monto_actual`, `icono`, `estado`, `creada_en`) VALUES
(1, 1, 'Viaje a la Playa', 4500.00, 665.00, '🏖️', 'activa', '2026-11-30 15:26:45'),
(2, 1, 'Audífonos Pro', 1800.00, 0.00, '🎧', 'pausada', '2026-11-30 15:26:45');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `rachas`
--

CREATE TABLE `rachas` (
  `id_racha` int(11) NOT NULL,
  `id_usuario` int(11) NOT NULL,
  `racha_actual` int(11) NOT NULL DEFAULT 0,
  `mejor_racha` int(11) NOT NULL DEFAULT 0,
  `ultima_fecha_ahorro` date DEFAULT NULL,
  `actualizada_en` datetime NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `rachas`
--

INSERT INTO `rachas` (`id_racha`, `id_usuario`, `racha_actual`, `mejor_racha`, `ultima_fecha_ahorro`, `actualizada_en`) VALUES
(1, 1, 4, 7, '2026-11-30', '2026-11-30 15:26:45');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

CREATE TABLE `usuarios` (
  `id_usuario` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `moneda` varchar(10) NOT NULL DEFAULT '$',
  `fecha_registro` datetime NOT NULL DEFAULT current_timestamp(),
  `ultimo_acceso` datetime NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `pin` varchar(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `usuarios`
--

INSERT INTO `usuarios` (`id_usuario`, `nombre`, `moneda`, `fecha_registro`, `ultimo_acceso`, `pin`) VALUES
(1, 'liz', '$', '2026-11-30 15:26:42', '2026-11-30 19:54:16', '2312');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuario_logros`
--

CREATE TABLE `usuario_logros` (
  `id_usuario_logro` int(11) NOT NULL,
  `id_usuario` int(11) NOT NULL,
  `id_logro` int(11) NOT NULL,
  `desbloqueado_en` datetime NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `usuario_logros`
--

INSERT INTO `usuario_logros` (`id_usuario_logro`, `id_usuario`, `id_logro`, `desbloqueado_en`) VALUES
(1, 1, 1, '2026-11-30 15:26:45'),
(2, 1, 3, '2026-11-30 15:26:45'),
(4, 1, 2, '2026-11-30 15:46:57');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `ahorros_hormiga`
--
ALTER TABLE `ahorros_hormiga`
  ADD PRIMARY KEY (`id_ahorro`),
  ADD KEY `fk_ahorros_usuario` (`id_usuario`),
  ADD KEY `fk_ahorros_meta` (`id_meta`),
  ADD KEY `fk_ahorros_categoria` (`id_categoria`);

--
-- Indices de la tabla `categorias_antojo`
--
ALTER TABLE `categorias_antojo`
  ADD PRIMARY KEY (`id_categoria`);

--
-- Indices de la tabla `logros`
--
ALTER TABLE `logros`
  ADD PRIMARY KEY (`id_logro`);

--
-- Indices de la tabla `mascotas`
--
ALTER TABLE `mascotas`
  ADD PRIMARY KEY (`id_mascota`),
  ADD KEY `fk_mascotas_usuario` (`id_usuario`);

--
-- Indices de la tabla `metas`
--
ALTER TABLE `metas`
  ADD PRIMARY KEY (`id_meta`),
  ADD KEY `fk_metas_usuario` (`id_usuario`);

--
-- Indices de la tabla `rachas`
--
ALTER TABLE `rachas`
  ADD PRIMARY KEY (`id_racha`),
  ADD UNIQUE KEY `id_usuario` (`id_usuario`);

--
-- Indices de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`id_usuario`);

--
-- Indices de la tabla `usuario_logros`
--
ALTER TABLE `usuario_logros`
  ADD PRIMARY KEY (`id_usuario_logro`),
  ADD UNIQUE KEY `uq_usuario_logro` (`id_usuario`,`id_logro`),
  ADD KEY `fk_ulogros_logro` (`id_logro`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `ahorros_hormiga`
--
ALTER TABLE `ahorros_hormiga`
  MODIFY `id_ahorro` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT de la tabla `categorias_antojo`
--
ALTER TABLE `categorias_antojo`
  MODIFY `id_categoria` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT de la tabla `logros`
--
ALTER TABLE `logros`
  MODIFY `id_logro` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT de la tabla `mascotas`
--
ALTER TABLE `mascotas`
  MODIFY `id_mascota` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT de la tabla `metas`
--
ALTER TABLE `metas`
  MODIFY `id_meta` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `rachas`
--
ALTER TABLE `rachas`
  MODIFY `id_racha` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  MODIFY `id_usuario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT de la tabla `usuario_logros`
--
ALTER TABLE `usuario_logros`
  MODIFY `id_usuario_logro` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `ahorros_hormiga`
--
ALTER TABLE `ahorros_hormiga`
  ADD CONSTRAINT `fk_ahorros_categoria` FOREIGN KEY (`id_categoria`) REFERENCES `categorias_antojo` (`id_categoria`) ON DELETE SET NULL ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_ahorros_meta` FOREIGN KEY (`id_meta`) REFERENCES `metas` (`id_meta`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_ahorros_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuarios` (`id_usuario`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Filtros para la tabla `mascotas`
--
ALTER TABLE `mascotas`
  ADD CONSTRAINT `fk_mascotas_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuarios` (`id_usuario`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Filtros para la tabla `metas`
--
ALTER TABLE `metas`
  ADD CONSTRAINT `fk_metas_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuarios` (`id_usuario`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Filtros para la tabla `rachas`
--
ALTER TABLE `rachas`
  ADD CONSTRAINT `fk_rachas_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuarios` (`id_usuario`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Filtros para la tabla `usuario_logros`
--
ALTER TABLE `usuario_logros`
  ADD CONSTRAINT `fk_ulogros_logro` FOREIGN KEY (`id_logro`) REFERENCES `logros` (`id_logro`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_ulogros_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuarios` (`id_usuario`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
