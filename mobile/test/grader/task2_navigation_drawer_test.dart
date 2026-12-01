import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:pacil_event_hub/screens/event_detail_screen.dart';
import 'package:pacil_event_hub/screens/event_form_screen.dart';
import 'package:pacil_event_hub/screens/event_list_screen.dart';
import 'package:pacil_event_hub/screens/home_screen.dart';
import 'package:pacil_event_hub/widgets/left_drawer.dart';
import 'package:pacil_event_hub/widgets/menu_card.dart';

import 'test_helpers.dart';

void main() {
  group('Tugas 2: Navigation, Drawer, dan Detail Screen', () {
    testWidgets(
      'LeftDrawer terbuka dan menampilkan seluruh opsi menu navigasi',
      (tester) async {
        await tester.pumpWidget(wrapWithApp(const HomeScreen()));

        final scaffoldState = tester.state<ScaffoldState>(find.byType(Scaffold));
        scaffoldState.openDrawer();
        await tester.pumpAndSettle();

        expect(find.byType(LeftDrawer), findsOneWidget);
        expect(find.text('Beranda'), findsOneWidget);
        expect(find.text('Daftar Acara'), findsWidgets);
        expect(find.text('Tambah Acara'), findsWidgets);
        expect(find.text('Mode Tamu (Belum Masuk)'), findsOneWidget);
      },
    );

    testWidgets(
      'Navigasi dari HomeScreen ke EventListScreen dan EventFormScreen berjalan',
      (tester) async {
        await tester.pumpWidget(wrapWithApp(const HomeScreen()));

        final listCard = find.ancestor(
          of: find.text('Daftar Acara'),
          matching: find.byType(MenuCard),
        );
        expect(listCard, findsOneWidget);

        await tester.ensureVisible(listCard);
        await tester.tap(listCard);
        await tester.pumpAndSettle();

        expect(find.byType(EventListScreen), findsOneWidget);

        final scaffoldState = tester.state<ScaffoldState>(
          find.byType(Scaffold).first,
        );
        scaffoldState.openDrawer();
        await tester.pumpAndSettle();

        final drawerAddTile = find.descendant(
          of: find.byType(LeftDrawer),
          matching: find.text('Tambah Acara'),
        );
        expect(drawerAddTile, findsOneWidget);

        await tester.tap(drawerAddTile);
        await tester.pumpAndSettle();

        expect(find.byType(EventFormScreen), findsOneWidget);
      },
    );

    testWidgets(
      'EventDetailScreen menampilkan metadata lengkap, badge Unggulan, dan tautan opsional',
      (tester) async {
        final featuredEvent = sampleEvent(
          title: 'Workshop Git & CI/CD',
          organizer: 'RISTEK UI',
          category: 'workshop',
          location: 'Auditorium Gedung B',
          eventDate: '2026-12-08',
          capacity: 120,
          rsvpCount: 30,
          registrationUrl: 'https://ristek.cs.ui.ac.id/',
          isFeatured: true,
        );

        await tester.pumpWidget(
          wrapWithApp(EventDetailScreen(event: featuredEvent)),
        );

        expect(find.text('Detail Acara'), findsOneWidget);
        expect(find.text('Workshop Git & CI/CD'), findsOneWidget);
        expect(find.text('RISTEK UI'), findsOneWidget);
        expect(find.text('Workshop'), findsOneWidget);
        expect(find.text('Unggulan'), findsOneWidget);
        expect(find.text('Auditorium Gedung B'), findsOneWidget);
        expect(find.text('30 / 120 peserta'), findsOneWidget);
        expect(find.text('https://ristek.cs.ui.ac.id/'), findsOneWidget);

        final plainEvent = sampleEvent(
          registrationUrl: null,
          isFeatured: false,
        );
        await tester.pumpWidget(
          wrapWithApp(EventDetailScreen(event: plainEvent)),
        );

        expect(find.text('Unggulan'), findsNothing);
        expect(find.text('Tautan Registrasi'), findsNothing);
      },
    );
  });
}
