// SINH TỰ ĐỘNG bởi `uid tokens export --to flutter` — đừng sửa tay.
import 'package:flutter/material.dart';

class UidTheme {
  UidTheme._();
  static final ColorScheme lightScheme = ColorScheme(
    brightness: Brightness.light,
    primary: const Color(0xFF141414),
    onPrimary: const Color(0xFFF7F5F0),
    secondary: const Color(0xFFEBE6DB),
    onSecondary: const Color(0xFF141414),
    surface: const Color(0xFFFFFEFB),
    onSurface: const Color(0xFF141414),
    error: const Color(0xFFDC2626),
    onError: const Color(0xFFF7F5F0),
    outline: const Color(0xFFDCD6C8),
  );
  static ThemeData get light => ThemeData(useMaterial3: true, colorScheme: lightScheme, scaffoldBackgroundColor: const Color(0xFFF7F5F0));
  static final ColorScheme darkScheme = ColorScheme(
    brightness: Brightness.dark,
    primary: const Color(0xFFD8C59A),
    onPrimary: const Color(0xFF0E0D0B),
    secondary: const Color(0xFF25221C),
    onSecondary: const Color(0xFFF3EFE6),
    surface: const Color(0xFF161411),
    onSurface: const Color(0xFFF3EFE6),
    error: const Color(0xFFF87171),
    onError: const Color(0xFF0E0D0B),
    outline: const Color(0xFF2F2B24),
  );
  static ThemeData get dark => ThemeData(useMaterial3: true, colorScheme: darkScheme, scaffoldBackgroundColor: const Color(0xFF0E0D0B));
}

class UidSpace {
  UidSpace._();
  static const double sPx = 1;
  static const double s0 = 0;
  static const double s1 = 4;
  static const double s2 = 8;
  static const double s3 = 12;
  static const double s4 = 16;
  static const double s5 = 20;
  static const double s6 = 24;
  static const double s8 = 32;
  static const double s10 = 40;
  static const double s12 = 48;
  static const double s16 = 64;
  static const double s20 = 80;
  static const double s24 = 96;
  static const double s32 = 128;
}

class UidRadius {
  UidRadius._();
  static const double none = 0;
  static const double xs = 2;
  static const double sm = 0;
  static const double md = 2;
  static const double lg = 2;
  static const double xl = 4;
  static const double xl2 = 24;
  static const double pill = 9999;
}

class UidMotion {
  UidMotion._();
  static const Duration instant = Duration(milliseconds: 50);
  static const Duration fast = Duration(milliseconds: 120);
  static const Duration base = Duration(milliseconds: 200);
  static const Duration moderate = Duration(milliseconds: 300);
  static const Duration slow = Duration(milliseconds: 450);
  static const Duration slower = Duration(milliseconds: 700);
  static const Duration reveal = Duration(milliseconds: 800);
}
