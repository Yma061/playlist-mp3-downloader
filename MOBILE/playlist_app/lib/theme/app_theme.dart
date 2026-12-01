import 'package:flutter/material.dart';

// ── Identité visuelle ───────────────────────────────────────────────────────
const kAccentRose    = Color(0xFFE8AEB7); // couleur principale
const kAccentSilver  = Color(0xFFC0C0C0); // couleur secondaire
const kAccentMauve   = Color(0xFFC9A9B0); // rose argenté intermédiaire
const kRoseDeep      = Color(0xFF6E4A52); // rose foncé (dégradés, texte blanc)
const kOnAccent      = Color(0xFF17171C); // texte sur fond rose ou argent

const kBg            = Color(0xFF17171C);
const kBg2           = Color(0xFF1F1F26);
const kText          = Color(0xFFF5F3F4);
const kMuted         = Color(0xFFA9A6AC);

// Couleurs des services tiers (conservées pour les reconnaître)
const kAccentSpotify    = Color(0xFF1db954);
const kAccentSoundCloud = Color(0xFFff5500);
const kAccentApple      = Color(0xFFfc3c44);

ThemeData darkTheme() => ThemeData(
  brightness: Brightness.dark,
  scaffoldBackgroundColor: kBg,
  colorScheme: const ColorScheme.dark(
    primary: kAccentRose,
    onPrimary: kOnAccent,
    secondary: kAccentSilver,
    onSecondary: kOnAccent,
    surface: kBg2,
  ),
  cardColor: kBg2,
  fontFamily: 'Roboto',
  appBarTheme: const AppBarTheme(
    backgroundColor: kBg2,
    foregroundColor: kText,
    elevation: 0,
  ),
  textTheme: const TextTheme(
    bodyMedium: TextStyle(color: kText),
    bodySmall:  TextStyle(color: kMuted),
  ),
);

ThemeData lightTheme() => ThemeData(
  brightness: Brightness.light,
  scaffoldBackgroundColor: const Color(0xFFF5F3F4),
  colorScheme: const ColorScheme.light(
    primary: kAccentRose,
    onPrimary: kOnAccent,
    secondary: kAccentSilver,
    onSecondary: kOnAccent,
    surface: Color(0xFFE7E3E5),
  ),
  cardColor: const Color(0xFFE7E3E5),
  fontFamily: 'Roboto',
  appBarTheme: const AppBarTheme(
    backgroundColor: Color(0xFFE7E3E5),
    foregroundColor: kBg,
    elevation: 0,
  ),
  textTheme: const TextTheme(
    bodyMedium: TextStyle(color: kBg),
    bodySmall:  TextStyle(color: Color(0xFF5F5A62)),
  ),
);
