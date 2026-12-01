import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:pacil_event_hub/screens/home_screen.dart';
import 'package:pacil_event_hub/widgets/info_card.dart';
import 'package:pacil_event_hub/widgets/item_card.dart';

import 'test_helpers.dart';

void main() {
  group('Tugas 1: Basic Flutter Widgets', () {
    testWidgets('InfoCard menampilkan title dan content dengan benar', (
      tester,
    ) async {
      await tester.pumpWidget(
        wrapWithApp(
          const Scaffold(
            body: InfoCard(title: 'Nama', content: 'Burhanuddin'),
          ),
        ),
      );

      expect(find.text('Nama'), findsOneWidget);
      expect(find.text('Burhanuddin'), findsOneWidget);
    });

    testWidgets(
      'ItemCard menampilkan label, ikon, SnackBar Tutorial 08, dan memicu onTap',
      (tester) async {
        var tapped = false;
        await tester.pumpWidget(
          wrapWithApp(
            Scaffold(
              body: ItemCard(
                item: ItemHomepage(
                  name: 'Daftar Acara',
                  icon: Icons.event_note,
                  color: Colors.indigo,
                  onTap: () => tapped = true,
                ),
              ),
            ),
          ),
        );

        expect(find.text('Daftar Acara'), findsOneWidget);
        expect(find.byIcon(Icons.event_note), findsOneWidget);

        await tester.tap(find.byType(ItemCard));
        await tester.pump();

        expect(tapped, isTrue);
        expect(
          find.text('Kamu telah menekan tombol Daftar Acara!'),
          findsOneWidget,
        );
      },
    );

    testWidgets(
      'HomeScreen merupakan StatelessWidget dengan 3 InfoCard dan 3 ItemCard',
      (tester) async {
        const home = HomeScreen(
          studentName: 'Dina Pratiwi',
          studentNpm: '2506123456',
          studentClass: 'PBP A',
        );
        expect(home, isA<StatelessWidget>());

        await tester.pumpWidget(wrapWithApp(home));

        expect(find.text('Pacil Event Hub'), findsOneWidget);
        expect(find.byType(InfoCard), findsNWidgets(3));
        expect(find.text('Dina Pratiwi'), findsOneWidget);
        expect(find.text('2506123456'), findsOneWidget);
        expect(find.text('PBP A'), findsOneWidget);

        expect(find.byType(ItemCard), findsNWidgets(3));
        expect(find.text('Daftar Acara'), findsOneWidget);
        expect(find.text('Tambah Acara'), findsOneWidget);
        expect(find.text('Masuk'), findsOneWidget);
      },
    );
  });
}
