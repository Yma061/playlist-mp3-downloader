import 'package:flutter/material.dart';
import '../theme/app_theme.dart';

class ModeCard extends StatelessWidget {
  final Color color;
  final String icon;
  final String title;
  final String desc;
  final VoidCallback onTap;

  const ModeCard({
    super.key,
    required this.color,
    required this.icon,
    required this.title,
    required this.desc,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        width: double.infinity,
        margin: const EdgeInsets.symmetric(horizontal: 20, vertical: 8),
        decoration: BoxDecoration(
          color: color,
          borderRadius: BorderRadius.circular(16),
        ),
        padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 20),
        child: Row(
          children: [
            Text(icon, style: const TextStyle(fontSize: 36)),
            const SizedBox(width: 16),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(title,
                      style: const TextStyle(
                          color: kOnAccent,
                          fontSize: 17,
                          fontWeight: FontWeight.bold)),
                  const SizedBox(height: 4),
                  Text(desc,
                      style: TextStyle(
                          color: kOnAccent.withValues(alpha: 0.7), fontSize: 13)),
                ],
              ),
            ),
            Icon(Icons.arrow_forward_ios, color: kOnAccent.withValues(alpha: 0.7), size: 16),
          ],
        ),
      ),
    );
  }
}
