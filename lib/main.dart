import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;

void main() {
  runApp(const AxoAhorroApp());
}

/// Cambia esta URL según tu entorno:
/// - Emulador Android con XAMPP/Flask local: 'http://10.0.2.2:5000'
/// - Celular físico en la misma red Wi-Fi: 'http://TU_IP_LOCAL:5000'
/// - Producción en Render: 'https://tu-backend-axoahorro.onrender.com'
const String apiBaseUrl = 'http://10.0.2.2:5000';

class TemaAjolote {
  final String key;
  final String nombre;
  final Color cuerpo;
  final Color branquias;
  final Color mejillas;

  const TemaAjolote({
    required this.key,
    required this.nombre,
    required this.cuerpo,
    required this.branquias,
    required this.mejillas,
  });
}

const Map<String, TemaAjolote> temasAjolote = {
  'rosa_clasico': TemaAjolote(
    key: 'rosa_clasico',
    nombre: 'Rosa Clásico',
    cuerpo: Color(0xFFFF7AA2),
    branquias: Color(0xFFFF477E),
    mejillas: Color(0xFFFFB3C6),
  ),
  'verde_lima': TemaAjolote(
    key: 'verde_lima',
    nombre: 'Verde Lima',
    cuerpo: Color(0xFFA3E635),
    branquias: Color(0xFF10B981),
    mejillas: Color(0xFFBEF264),
  ),
  'morado_mistico': TemaAjolote(
    key: 'morado_mistico',
    nombre: 'Morado Místico',
    cuerpo: Color(0xFFA78BFA),
    branquias: Color(0xFF7C3AED),
    mejillas: Color(0xFFDDD6FE),
  ),
  'dorado_ajolote': TemaAjolote(
    key: 'dorado_ajolote',
    nombre: 'Dorado Ajolote',
    cuerpo: Color(0xFFFBBF24),
    branquias: Color(0xFFF59E0B),
    mejillas: Color(0xFFFDE68A),
  ),
};

class AxoAhorroApp extends StatelessWidget {
  const AxoAhorroApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'AxoAhorro',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        scaffoldBackgroundColor: const Color(0xFFFDFBF7),
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF10B981),
          primary: const Color(0xFF10B981),
          secondary: const Color(0xFFFF6B8B),
          surface: Colors.white,
        ),
      ),
      home: const OnboardingNombreScreen(),
    );
  }
}

/// Widget personalizado que dibuja al ajolote con sus 6 branquias externas
class AjoloteAvatar extends StatelessWidget {
  final TemaAjolote tema;
  final double size;

  const AjoloteAvatar({
    super.key,
    required this.tema,
    this.size = 130,
  });

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      width: size,
      height: size * 0.85,
      child: CustomPaint(
        painter: _AjolotePainter(tema),
      ),
    );
  }
}

class _AjolotePainter extends CustomPainter {
  final TemaAjolote tema;
  _AjolotePainter(this.tema);

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;

    final paintCuerpo = Paint()..color = tema.cuerpo;
    final paintBranquias = Paint()..color = tema.branquias;
    final paintMejillas = Paint()..color = tema.mejillas;
    final paintOjos = Paint()..color = const Color(0xFF1E293B);
    final paintBrillo = Paint()..color = Colors.white;

    // 3 branquias izquierdas
    for (int i = 0; i < 3; i++) {
      final y = h * (0.30 + i * 0.16);
      canvas.drawRRect(
        RRect.fromRectAndRadius(
          Rect.fromCenter(center: Offset(w * 0.18, y), width: w * 0.22, height: h * 0.09),
          const Radius.circular(12),
        ),
        paintBranquias,
      );
    }

    // 3 branquias derechas
    for (int i = 0; i < 3; i++) {
      final y = h * (0.30 + i * 0.16);
      canvas.drawRRect(
        RRect.fromRectAndRadius(
          Rect.fromCenter(center: Offset(w * 0.82, y), width: w * 0.22, height: h * 0.09),
          const Radius.circular(12),
        ),
        paintBranquias,
      );
    }

    // Cabeza redondeada
    canvas.drawRRect(
      RRect.fromRectAndRadius(
        Rect.fromCenter(center: Offset(w * 0.5, h * 0.52), width: w * 0.58, height: h * 0.62),
        Radius.circular(w * 0.28),
      ),
      paintCuerpo,
    );

    // Mejillas
    canvas.drawOval(
      Rect.fromCenter(center: Offset(w * 0.34, h * 0.62), width: w * 0.11, height: h * 0.07),
      paintMejillas,
    );
    canvas.drawOval(
      Rect.fromCenter(center: Offset(w * 0.66, h * 0.62), width: w * 0.11, height: h * 0.07),
      paintMejillas,
    );

    // Ojos y brillos
    canvas.drawCircle(Offset(w * 0.38, h * 0.47), w * 0.055, paintOjos);
    canvas.drawCircle(Offset(w * 0.62, h * 0.47), w * 0.055, paintOjos);
    canvas.drawCircle(Offset(w * 0.365, h * 0.45), w * 0.02, paintBrillo);
    canvas.drawCircle(Offset(w * 0.605, h * 0.45), w * 0.02, paintBrillo);

    // Sonrisa
    final smilePaint = Paint()
      ..color = const Color(0xFF1E293B)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 3
      ..strokeCap = StrokeCap.round;

    final path = Path()
      ..moveTo(w * 0.44, h * 0.66)
      ..quadraticBezierTo(w * 0.50, h * 0.74, w * 0.56, h * 0.66);
    canvas.drawPath(path, smilePaint);
  }

  @override
  bool shouldRepaint(covariant _AjolotePainter oldDelegate) =>
      oldDelegate.tema.key != tema.key;
}

/// 1. Pantalla de Inicio: solo pide el nombre (sin Facebook, Google ni contraseñas)
class OnboardingNombreScreen extends StatefulWidget {
  const OnboardingNombreScreen({super.key});

  @override
  State<OnboardingNombreScreen> createState() => _OnboardingNombreScreenState();
}

class _OnboardingNombreScreenState extends State<OnboardingNombreScreen> {
  final TextEditingController _nombreController = TextEditingController();
  String _temaSeleccionado = 'rosa_clasico';
  bool _cargando = false;

  Future<void> _entrar() async {
    final nombre = _nombreController.text.trim();
    if (nombre.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Por favor escribe tu nombre para continuar')),
      );
      return;
    }

    setState(() => _cargando = true);
    try {
      final resUsuario = await http.post(
        Uri.parse('$apiBaseUrl/api/usuario'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({'nombre': nombre}),
      );

      if (resUsuario.statusCode != 200) {
        throw Exception('Error del servidor (${resUsuario.statusCode})');
      }

      Map<String, dynamic> estado = jsonDecode(resUsuario.body);
      final int idUsuario = estado['usuario']['id_usuario'];

      // Aplicamos el color elegido del ajolote
      final resMascota = await http.put(
        Uri.parse('$apiBaseUrl/api/mascota/$idUsuario'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({'tema_color': _temaSeleccionado}),
      );
      if (resMascota.statusCode == 200) {
        estado = jsonDecode(resMascota.body);
      }

      if (!mounted) return;
      Navigator.pushReplacement(
        context,
        MaterialPageRoute(
          builder: (_) => DashboardAxoScreen(estadoInicial: estado),
        ),
      );
    } catch (e) {
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('No se pudo conectar con Flask: $e')),
      );
    } finally {
      if (mounted) setState(() => _cargando = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final temaActual = temasAjolote[_temaSeleccionado]!;

    return Scaffold(
      body: SafeArea(
        child: Center(
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(24),
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 440),
              child: Container(
                padding: const EdgeInsets.all(28),
                decoration: BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.circular(30),
                  border: Border.all(color: const Color(0xFFE5E7EB)),
                ),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Container(
                      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                      decoration: BoxDecoration(
                        color: const Color(0xFFF4FBF8),
                        borderRadius: BorderRadius.circular(20),
                      ),
                      child: const Text(
                        'Sin correos ni contraseñas • Solo tu nombre',
                        style: TextStyle(
                          fontSize: 12,
                          fontWeight: FontWeight.w700,
                          color: Color(0xFF059669),
                        ),
                      ),
                    ),
                    const SizedBox(height: 16),
                    AjoloteAvatar(tema: temaActual, size: 150),
                    const SizedBox(height: 8),
                    const Text(
                      'AxoAhorro',
                      style: TextStyle(
                        fontSize: 28,
                        fontWeight: FontWeight.w800,
                        color: Color(0xFF1E293B),
                      ),
                    ),
                    const SizedBox(height: 4),
                    const Text(
                      'Elige el color de tu ajolote y escribe tu nombre',
                      textAlign: TextAlign.center,
                      style: TextStyle(fontSize: 13, color: Color(0xFF64748B)),
                    ),
                    const SizedBox(height: 16),
                    Wrap(
                      spacing: 12,
                      children: temasAjolote.values.map((t) {
                        final seleccionado = t.key == _temaSeleccionado;
                        return GestureDetector(
                          onTap: () => setState(() => _temaSeleccionado = t.key),
                          child: Container(
                            width: 38,
                            height: 38,
                            decoration: BoxDecoration(
                              color: t.cuerpo,
                              shape: BoxShape.circle,
                              border: Border.all(
                                color: seleccionado ? const Color(0xFF1E293B) : Colors.white,
                                width: seleccionado ? 3 : 2,
                              ),
                            ),
                          ),
                        );
                      }).toList(),
                    ),
                    const SizedBox(height: 20),
                    TextField(
                      controller: _nombreController,
                      textAlign: TextAlign.center,
                      style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
                      decoration: InputDecoration(
                        hintText: 'Tu nombre (ej. Liz)',
                        filled: true,
                        fillColor: const Color(0xFFF4FBF8),
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(18),
                          borderSide: const BorderSide(color: Color(0xFFE5E7EB)),
                        ),
                      ),
                    ),
                    const SizedBox(height: 16),
                    SizedBox(
                      width: double.infinity,
                      height: 52,
                      child: ElevatedButton(
                        onPressed: _cargando ? null : _entrar,
                        style: ElevatedButton.styleFrom(
                          backgroundColor: const Color(0xFF10B981),
                          foregroundColor: Colors.white,
                          shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(18),
                          ),
                        ),
                        child: _cargando
                            ? const CircularProgressIndicator(color: Colors.white)
                            : const Text(
                                '¡Empezar a ahorrar!',
                                style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800),
                              ),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}

/// 2. Tablero principal conectado al backend Flask (GET, POST, PUT, DELETE)
class DashboardAxoScreen extends StatefulWidget {
  final Map<String, dynamic> estadoInicial;

  const DashboardAxoScreen({super.key, required this.estadoInicial});

  @override
  State<DashboardAxoScreen> createState() => _DashboardAxoScreenState();
}

class _DashboardAxoScreenState extends State<DashboardAxoScreen> {
  late Map<String, dynamic> _estado;
  final TextEditingController _conceptoCtrl = TextEditingController();
  final TextEditingController _montoCtrl = TextEditingController();

  @override
  void initState() {
    super.initState();
    _estado = widget.estadoInicial;
  }

  int get _idUsuario => _estado['usuario']['id_usuario'];

  Future<void> _cambiarColorAjolote(String temaKey) async {
    final res = await http.put(
      Uri.parse('$apiBaseUrl/api/mascota/$_idUsuario'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode({'tema_color': temaKey}),
    );
    if (res.statusCode == 200) {
      setState(() => _estado = jsonDecode(res.body));
    }
  }

  Future<void> _registrarAhorro(String concepto, double monto, [int? idCategoria]) async {
    final res = await http.post(
      Uri.parse('$apiBaseUrl/api/ahorros'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode({
        'id_usuario': _idUsuario,
        'id_categoria': idCategoria,
        'concepto': concepto,
        'monto': monto,
        'confirmado': true,
      }),
    );
    if (res.statusCode == 201) {
      final data = jsonDecode(res.body);
      setState(() => _estado = data['estado']);
    }
  }

  Future<void> _toggleConfirmado(Map<String, dynamic> ahorro) async {
    final res = await http.put(
      Uri.parse('$apiBaseUrl/api/ahorros/${ahorro['id_ahorro']}'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode({'confirmado': !(ahorro['confirmado'] as bool)}),
    );
    if (res.statusCode == 200) {
      final data = jsonDecode(res.body);
      setState(() => _estado = data['estado']);
    }
  }

  Future<void> _eliminarAhorro(int idAhorro) async {
    final res = await http.delete(Uri.parse('$apiBaseUrl/api/ahorros/$idAhorro'));
    if (res.statusCode == 200) {
      final data = jsonDecode(res.body);
      setState(() => _estado = data['estado']);
    }
  }

  @override
  Widget build(BuildContext context) {
    final usuario = _estado['usuario'];
    final mascota = _estado['mascota'];
    final meta = _estado['meta'];
    final racha = _estado['racha'];
    final List categorias = _estado['categorias'] ?? [];
    final List ahorros = _estado['ahorros'] ?? [];

    final String temaKey = mascota?['tema_color'] ?? 'rosa_clasico';
    final TemaAjolote temaActual = temasAjolote[temaKey] ?? temasAjolote['rosa_clasico']!;
    final double porcentaje = (meta?['porcentaje'] ?? 0).toDouble();

    return Scaffold(
      appBar: AppBar(
        backgroundColor: Colors.white,
        elevation: 0,
        title: Text(
          '¡HOLA, ${usuario['nombre'].toString().toUpperCase()}!',
          style: const TextStyle(
            fontWeight: FontWeight.w800,
            color: Color(0xFF1E293B),
          ),
        ),
        actions: [
          Padding(
            padding: const EdgeInsets.only(right: 12),
            child: Chip(
              backgroundColor: const Color(0xFFFFF7ED),
              label: Text(
                '🔥 ${racha?['racha_actual'] ?? 0} días',
                style: const TextStyle(
                  fontWeight: FontWeight.bold,
                  color: Color(0xFFEA580C),
                ),
              ),
            ),
          ),
        ],
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 900),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                // Tarjeta de Ajolote + Meta
                Container(
                  padding: const EdgeInsets.all(20),
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(24),
                    border: Border.all(color: const Color(0xFFE5E7EB)),
                  ),
                  child: Column(
                    children: [
                      Row(
                        mainAxisAlignment: MainAxisAlignment.spaceBetween,
                        children: [
                          Text(
                            '${meta?['icono'] ?? '🏖️'} ${meta?['titulo'] ?? 'Meta'}',
                            style: const TextStyle(
                              fontSize: 18,
                              fontWeight: FontWeight.w800,
                              color: Color(0xFF1E293B),
                            ),
                          ),
                          Row(
                            children: temasAjolote.values.map((t) {
                              return GestureDetector(
                                onTap: () => _cambiarColorAjolote(t.key),
                                child: Container(
                                  margin: const EdgeInsets.only(left: 6),
                                  width: 24,
                                  height: 24,
                                  decoration: BoxDecoration(
                                    color: t.cuerpo,
                                    shape: BoxShape.circle,
                                    border: Border.all(
                                      color: t.key == temaKey
                                          ? const Color(0xFF1E293B)
                                          : Colors.transparent,
                                      width: 2,
                                    ),
                                  ),
                                ),
                              );
                            }).toList(),
                          ),
                        ],
                      ),
                      const SizedBox(height: 10),
                      AjoloteAvatar(tema: temaActual, size: 120),
                      const SizedBox(height: 8),
                      LinearProgressIndicator(
                        value: (porcentaje / 100).clamp(0.0, 1.0),
                        minHeight: 12,
                        borderRadius: BorderRadius.circular(10),
                        backgroundColor: const Color(0xFFF4FBF8),
                        color: const Color(0xFF10B981),
                      ),
                      const SizedBox(height: 8),
                      Row(
                        mainAxisAlignment: MainAxisAlignment.spaceBetween,
                        children: [
                          Text(
                            '\$${meta?['monto_actual']} / \$${meta?['monto_objetivo']}',
                            style: const TextStyle(
                              fontWeight: FontWeight.bold,
                              color: Color(0xFF059669),
                            ),
                          ),
                          Text(
                            '${porcentaje.toStringAsFixed(1)}%',
                            style: const TextStyle(
                              fontWeight: FontWeight.bold,
                              color: Color(0xFF6366F1),
                            ),
                          ),
                        ],
                      ),
                    ],
                  ),
                ),

                const SizedBox(height: 16),

                // Botones Rápidos de Antojos Evitados
                const Text(
                  '⚡ Antojo evitado (1 toque)',
                  style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800),
                ),
                const SizedBox(height: 8),
                Wrap(
                  spacing: 8,
                  runSpacing: 8,
                  children: categorias.map<Widget>((cat) {
                    return ActionChip(
                      backgroundColor: const Color(0xFFF4FBF8),
                      side: const BorderSide(color: Color(0xFF10B981)),
                      label: Text(
                        '${cat['emoji']} ${cat['nombre']} (+\$${cat['monto_sugerido']})',
                        style: const TextStyle(fontWeight: FontWeight.bold),
                      ),
                      onPressed: () => _registrarAhorro(
                        'Evité ${cat['nombre']}',
                        (cat['monto_sugerido'] as num).toDouble(),
                        cat['id_categoria'],
                      ),
                    );
                  }).toList(),
                ),

                const SizedBox(height: 16),

                // Campo para agregar ahorro personalizado
                Container(
                  padding: const EdgeInsets.all(14),
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(20),
                    border: Border.all(color: const Color(0xFFE5E7EB)),
                  ),
                  child: Row(
                    children: [
                      Expanded(
                        flex: 2,
                        child: TextField(
                          controller: _conceptoCtrl,
                          decoration: const InputDecoration(
                            hintText: 'Antojo evitado...',
                            border: InputBorder.none,
                          ),
                        ),
                      ),
                      Expanded(
                        child: TextField(
                          controller: _montoCtrl,
                          keyboardType: TextInputType.number,
                          decoration: const InputDecoration(
                            hintText: '\$ Monto',
                            border: InputBorder.none,
                          ),
                        ),
                      ),
                      ElevatedButton(
                        style: ElevatedButton.styleFrom(
                          backgroundColor: const Color(0xFF10B981),
                          foregroundColor: Colors.white,
                        ),
                        onPressed: () {
                          final concepto = _conceptoCtrl.text.trim();
                          final monto = double.tryParse(_montoCtrl.text) ?? 0;
                          if (concepto.isNotEmpty && monto > 0) {
                            _registrarAhorro(concepto, monto);
                            _conceptoCtrl.clear();
                            _montoCtrl.clear();
                          }
                        },
                        child: const Text('Guardar'),
                      ),
                    ],
                  ),
                ),

                const SizedBox(height: 16),

                // ListView con Checkbox para marcar/confirmar y botón de eliminar
                const Text(
                  '📜 Victorias de Ahorro',
                  style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800),
                ),
                const SizedBox(height: 8),
                ListView.separated(
                  shrinkWrap: true,
                  physics: const NeverScrollableScrollPhysics(),
                  itemCount: ahorros.length,
                  separatorBuilder: (_, __) => const SizedBox(height: 8),
                  itemBuilder: (context, index) {
                    final item = ahorros[index];
                    final bool confirmado = item['confirmado'] ?? true;
                    return Container(
                      decoration: BoxDecoration(
                        color: Colors.white,
                        borderRadius: BorderRadius.circular(18),
                        border: Border.all(color: const Color(0xFFE5E7EB)),
                      ),
                      child: ListTile(
                        leading: Checkbox(
                          activeColor: const Color(0xFF10B981),
                          value: confirmado,
                          onChanged: (_) => _toggleConfirmado(item),
                        ),
                        title: Text(
                          '${item['categoria_emoji'] ?? '✨'} ${item['concepto']}',
                          style: TextStyle(
                            fontWeight: FontWeight.bold,
                            decoration: confirmado ? null : TextDecoration.lineThrough,
                          ),
                        ),
                        subtitle: Text(
                          '+\$${(item['monto'] as num).toStringAsFixed(2)}',
                          style: const TextStyle(
                            color: Color(0xFF059669),
                            fontWeight: FontWeight.w700,
                          ),
                        ),
                        trailing: IconButton(
                          icon: const Icon(Icons.delete_outline, color: Color(0xFFFF6B8B)),
                          onPressed: () => _eliminarAhorro(item['id_ahorro']),
                        ),
                      ),
                    );
                  },
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
} 
