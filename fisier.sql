--
-- PostgreSQL database dump
--

-- Dumped from database version 17.1
-- Dumped by pg_dump version 17.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: videostore_categorie; Type: TABLE DATA; Schema: django; Owner: alex
--

INSERT INTO django.videostore_categorie (id_categorie, nume, descriere, culoare, sigla, prioritate_afisare) VALUES (1, 'RPG', 'Role Playing Game este una dintre cele mai populare categorii de jocuri care ofera jucatoriilor o evadare din realitate.', '#0ade20', 'sigle_categorii/rpg.jpg', 1);
INSERT INTO django.videostore_categorie (id_categorie, nume, descriere, culoare, sigla, prioritate_afisare) VALUES (2, 'Shooter', 'Shooterele sunt jocurile in care iti impusti inamicii, de obiecei sunt extrem de competitive. Un exemplu celeblu este CS:GO.', '#b5ea06', 'sigle_categorii/shooter.jpg', 2);
INSERT INTO django.videostore_categorie (id_categorie, nume, descriere, culoare, sigla, prioritate_afisare) VALUES (3, 'Action', 'Jocuri pline de actiune in care nu ai niciun moment sa te plictisesti.', '#f50719', 'sigle_categorii/action.jpg', 3);
INSERT INTO django.videostore_categorie (id_categorie, nume, descriere, culoare, sigla, prioritate_afisare) VALUES (4, 'Strategy', 'Categoria de jocuri pentru persoanele care prefera sa stea sa se gandeasca si sa creeze un plan', '#257FCE', '', 5);
INSERT INTO django.videostore_categorie (id_categorie, nume, descriere, culoare, sigla, prioritate_afisare) VALUES (5, 'Sport', 'Pentru iubitorii de sporturi si senzatii tari.', '#a807f5', '', 4);


--
-- Name: videostore_categorie_id_categorie_seq; Type: SEQUENCE SET; Schema: django; Owner: alex
--

SELECT pg_catalog.setval('django.videostore_categorie_id_categorie_seq', 5, true);


--
-- PostgreSQL database dump complete
--

--
-- PostgreSQL database dump
--

-- Dumped from database version 17.1
-- Dumped by pg_dump version 17.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: videostore_dezvoltator; Type: TABLE DATA; Schema: django; Owner: alex
--

INSERT INTO django.videostore_dezvoltator (id_dezvoltator, nume, tara_origine, an_infiintare, site_web) VALUES (1, 'RockyStar Games', 'SUA', 1998, 'https://www.rockstargames.com/');
INSERT INTO django.videostore_dezvoltator (id_dezvoltator, nume, tara_origine, an_infiintare, site_web) VALUES (2, 'Mojand', 'SUA', 2003, 'https://www.minecraft.net/en-us');
INSERT INTO django.videostore_dezvoltator (id_dezvoltator, nume, tara_origine, an_infiintare, site_web) VALUES (3, 'Valve', 'Japonia', 1998, 'https://store.steampowered.com/');
INSERT INTO django.videostore_dezvoltator (id_dezvoltator, nume, tara_origine, an_infiintare, site_web) VALUES (4, 'Tanti Nuti', 'Romania', NULL, NULL);
INSERT INTO django.videostore_dezvoltator (id_dezvoltator, nume, tara_origine, an_infiintare, site_web) VALUES (5, 'CD_Alot', 'Franta', 2024, NULL);


--
-- Name: videostore_dezvoltator_id_dezvoltator_seq; Type: SEQUENCE SET; Schema: django; Owner: alex
--

SELECT pg_catalog.setval('django.videostore_dezvoltator_id_dezvoltator_seq', 5, true);


--
-- PostgreSQL database dump complete
--

--
-- PostgreSQL database dump
--

-- Dumped from database version 17.1
-- Dumped by pg_dump version 17.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: videostore_platforma; Type: TABLE DATA; Schema: django; Owner: alex
--

INSERT INTO django.videostore_platforma (id_platforma, nume, producator, tip_suport, este_activa) VALUES (1, 'PC', 'TooMany', 'HIBRID', true);
INSERT INTO django.videostore_platforma (id_platforma, nume, producator, tip_suport, este_activa) VALUES (2, 'PS 2', 'Sony', 'FIZIC', false);
INSERT INTO django.videostore_platforma (id_platforma, nume, producator, tip_suport, este_activa) VALUES (3, 'PS 5', 'Sony', 'HIBRID', true);
INSERT INTO django.videostore_platforma (id_platforma, nume, producator, tip_suport, este_activa) VALUES (4, 'SteamDeck', 'Valve', 'DIGITAL', true);
INSERT INTO django.videostore_platforma (id_platforma, nume, producator, tip_suport, este_activa) VALUES (5, 'Xbox X', 'Microsoft', 'HIBRID', true);


--
-- Name: videostore_platforma_id_platforma_seq; Type: SEQUENCE SET; Schema: django; Owner: alex
--

SELECT pg_catalog.setval('django.videostore_platforma_id_platforma_seq', 5, true);


--
-- PostgreSQL database dump complete
--

--
-- PostgreSQL database dump
--

-- Dumped from database version 17.1
-- Dumped by pg_dump version 17.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: videostore_companiepartenera; Type: TABLE DATA; Schema: django; Owner: alex
--

INSERT INTO django.videostore_companiepartenera (id_partener, nume, tara_sediu, tip_parteneriat, email_contact) VALUES (1, 'Altex', 'Romania', 'FIZIC', 'altex@gmail.com');
INSERT INTO django.videostore_companiepartenera (id_partener, nume, tara_sediu, tip_parteneriat, email_contact) VALUES (2, 'Valve', 'SUA', 'DIGITAL', 'valve@gmail.com');
INSERT INTO django.videostore_companiepartenera (id_partener, nume, tara_sediu, tip_parteneriat, email_contact) VALUES (3, 'alibaba', 'Japonia', 'LICENTIERE', 'alibaba@hotmail.com');
INSERT INTO django.videostore_companiepartenera (id_partener, nume, tara_sediu, tip_parteneriat, email_contact) VALUES (4, 'emag', 'Romania', 'FIZIC', 'emag@yahoo.com');
INSERT INTO django.videostore_companiepartenera (id_partener, nume, tara_sediu, tip_parteneriat, email_contact) VALUES (5, 'korean Gaming', 'N Korea', 'DIGITAL', 'kgaming@gmail.com');


--
-- Name: videostore_companiepartenera_id_partener_seq; Type: SEQUENCE SET; Schema: django; Owner: alex
--

SELECT pg_catalog.setval('django.videostore_companiepartenera_id_partener_seq', 5, true);


--
-- PostgreSQL database dump complete
--

--
-- PostgreSQL database dump
--

-- Dumped from database version 17.1
-- Dumped by pg_dump version 17.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: videostore_jocvideo; Type: TABLE DATA; Schema: django; Owner: alex
--

INSERT INTO django.videostore_jocvideo (id_joc, titlu, descriere, limbi_disponibile, pret, stoc, data_lansare, rating_pegi, este_editie_limitata, categorie_id, dezvoltator_id) VALUES (1, 'CS 2', 'CS:GO dar cu lag', '["RO", "EN"]', 19.99, 123, '2025-09-17', 'PEGI 16', false, 2, 3);
INSERT INTO django.videostore_jocvideo (id_joc, titlu, descriere, limbi_disponibile, pret, stoc, data_lansare, rating_pegi, este_editie_limitata, categorie_id, dezvoltator_id) VALUES (2, 'CS 3', 'Este un mit', '[]', 999, 0, NULL, 'PEGI 18', false, 2, 3);
INSERT INTO django.videostore_jocvideo (id_joc, titlu, descriere, limbi_disponibile, pret, stoc, data_lansare, rating_pegi, este_editie_limitata, categorie_id, dezvoltator_id) VALUES (3, 'Minecraft', 'CEL MAI BUN JOC', '["EN"]', 20, 99, '2026-12-17', 'PEGI 12', false, 1, 2);
INSERT INTO django.videostore_jocvideo (id_joc, titlu, descriere, limbi_disponibile, pret, stoc, data_lansare, rating_pegi, este_editie_limitata, categorie_id, dezvoltator_id) VALUES (5, 'STEP', 'Esti un snowboarder.', '[]', 23, 412, '2026-12-14', 'PEGI 7', false, 5, 5);
INSERT INTO django.videostore_jocvideo (id_joc, titlu, descriere, limbi_disponibile, pret, stoc, data_lansare, rating_pegi, este_editie_limitata, categorie_id, dezvoltator_id) VALUES (6, 'GTA 5', 'The GOAT', '["FR", "EN"]', 60, 13, '2026-04-07', 'PEGI 16', false, 1, 1);
INSERT INTO django.videostore_jocvideo (id_joc, titlu, descriere, limbi_disponibile, pret, stoc, data_lansare, rating_pegi, este_editie_limitata, categorie_id, dezvoltator_id) VALUES (7, 'GTA 7', 'Moare universul inainte sa apara.', '[]', 99999, 0, NULL, 'PEGI 18', false, 1, 1);
INSERT INTO django.videostore_jocvideo (id_joc, titlu, descriere, limbi_disponibile, pret, stoc, data_lansare, rating_pegi, este_editie_limitata, categorie_id, dezvoltator_id) VALUES (8, 'WW2', 'Joc de strategie in care comazi armatele tarilor din WW2', '[]', 32, 412, '2026-12-20', 'PEGI 16', false, 4, 5);
INSERT INTO django.videostore_jocvideo (id_joc, titlu, descriere, limbi_disponibile, pret, stoc, data_lansare, rating_pegi, este_editie_limitata, categorie_id, dezvoltator_id) VALUES (10, 'Minesweeper', 'joc de strategie tip puzzle cu cifre si bombe', '["EN"]', 1, 999999, '2026-09-15', 'PEGI 3', false, 4, 4);
INSERT INTO django.videostore_jocvideo (id_joc, titlu, descriere, limbi_disponibile, pret, stoc, data_lansare, rating_pegi, este_editie_limitata, categorie_id, dezvoltator_id) VALUES (4, 'Minecraft Dungeons', 'Mai prost ca originalul', '[]', 120, 25, '2026-12-17', 'PEGI 3', true, 1, 2);
INSERT INTO django.videostore_jocvideo (id_joc, titlu, descriere, limbi_disponibile, pret, stoc, data_lansare, rating_pegi, este_editie_limitata, categorie_id, dezvoltator_id) VALUES (9, 'Far Cry 8', 'Sincer nu stiu', '[]', 312, 521, '2026-12-25', 'PEGI 12', false, 3, 4);
INSERT INTO django.videostore_jocvideo (id_joc, titlu, descriere, limbi_disponibile, pret, stoc, data_lansare, rating_pegi, este_editie_limitata, categorie_id, dezvoltator_id) VALUES (12, 'Adaaw', 'dafaf aadawd afawd afaaw', '[]', 255.5, 33, '2004-02-12', 'PEGI 7', true, 4, 4);


--
-- Name: videostore_jocvideo_id_joc_seq; Type: SEQUENCE SET; Schema: django; Owner: alex
--

SELECT pg_catalog.setval('django.videostore_jocvideo_id_joc_seq', 12, true);


--
-- PostgreSQL database dump complete
--

--
-- PostgreSQL database dump
--

-- Dumped from database version 17.1
-- Dumped by pg_dump version 17.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: videostore_dlc; Type: TABLE DATA; Schema: django; Owner: alex
--

INSERT INTO django.videostore_dlc (id, nr_expansiune, titlu, pret_suplimentar, data_lansare, dimensiune_gb, joc_id) VALUES (1, 1, 'Actually the Whole World', 10, '2026-12-17', 1, 8);
INSERT INTO django.videostore_dlc (id, nr_expansiune, titlu, pret_suplimentar, data_lansare, dimensiune_gb, joc_id) VALUES (2, 2, 'Nuclear', 30, '2026-12-19', 2, 8);
INSERT INTO django.videostore_dlc (id, nr_expansiune, titlu, pret_suplimentar, data_lansare, dimensiune_gb, joc_id) VALUES (3, 3, 'Lightsaber Addition', 10, NULL, 1, 8);
INSERT INTO django.videostore_dlc (id, nr_expansiune, titlu, pret_suplimentar, data_lansare, dimensiune_gb, joc_id) VALUES (4, 1, 'alex Skin', 0, '2026-12-08', NULL, 3);
INSERT INTO django.videostore_dlc (id, nr_expansiune, titlu, pret_suplimentar, data_lansare, dimensiune_gb, joc_id) VALUES (5, 2, 'Cape Skin', 10, '2026-12-17', 0.2, 3);
INSERT INTO django.videostore_dlc (id, nr_expansiune, titlu, pret_suplimentar, data_lansare, dimensiune_gb, joc_id) VALUES (6, 1, 'Goats', 2, NULL, 2, 7);
INSERT INTO django.videostore_dlc (id, nr_expansiune, titlu, pret_suplimentar, data_lansare, dimensiune_gb, joc_id) VALUES (7, 1, 'GUNS', 20, '2026-12-18', 0.4, 4);


--
-- Name: videostore_dlc_id_seq; Type: SEQUENCE SET; Schema: django; Owner: alex
--

SELECT pg_catalog.setval('django.videostore_dlc_id_seq', 7, true);


--
-- PostgreSQL database dump complete
--

--
-- PostgreSQL database dump
--

-- Dumped from database version 17.1
-- Dumped by pg_dump version 17.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: videostore_sediumagazin; Type: TABLE DATA; Schema: django; Owner: alex
--

INSERT INTO django.videostore_sediumagazin (id_sediu, nume_sediu, adresa_completa, telefon_contact, are_zona_testare) VALUES (1, 'Bucuresti Central', 'Str Intai nr. 1', '0712345678', true);
INSERT INTO django.videostore_sediumagazin (id_sediu, nume_sediu, adresa_completa, telefon_contact, are_zona_testare) VALUES (2, 'Bucuresti Maniu', 'Iuliu maniu 24', '0711222333', false);
INSERT INTO django.videostore_sediumagazin (id_sediu, nume_sediu, adresa_completa, telefon_contact, are_zona_testare) VALUES (3, 'Cluj Central', 'str garsonierei nr 1', '0745678901', true);
INSERT INTO django.videostore_sediumagazin (id_sediu, nume_sediu, adresa_completa, telefon_contact, are_zona_testare) VALUES (4, 'Brasov Central', 'Str Ursului', '0799888777', false);
INSERT INTO django.videostore_sediumagazin (id_sediu, nume_sediu, adresa_completa, telefon_contact, are_zona_testare) VALUES (5, 'Cluj Secundar', 'Str bogatiei 2', '0798765432', false);


--
-- Name: videostore_sediumagazin_id_sediu_seq; Type: SEQUENCE SET; Schema: django; Owner: alex
--

SELECT pg_catalog.setval('django.videostore_sediumagazin_id_sediu_seq', 5, true);


--
-- PostgreSQL database dump complete
--

--
-- PostgreSQL database dump
--

-- Dumped from database version 17.1
-- Dumped by pg_dump version 17.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: videostore_evenimentpromotional; Type: TABLE DATA; Schema: django; Owner: alex
--

INSERT INTO django.videostore_evenimentpromotional (id_eveniment, titlu, descriere, data_ora_inceput, tip_eveniment, sediu_id) VALUES (1, 'Turneu CS2', 'Incearca sa casti 5 runde de 1v1 si primesti un skin.', '2026-12-17 08:26:29+02', 'TURNEU', 1);
INSERT INTO django.videostore_evenimentpromotional (id_eveniment, titlu, descriere, data_ora_inceput, tip_eveniment, sediu_id) VALUES (2, 'Sarbotorim imposibilul(GTA 7)', 'Nu credeam ca o sa il apucam dar uita-ne aici', '2026-12-25 08:00:00+02', 'LANSARE', 2);
INSERT INTO django.videostore_evenimentpromotional (id_eveniment, titlu, descriere, data_ora_inceput, tip_eveniment, sediu_id) VALUES (3, 'Reduceri Saptamanale CS', 'Reducere la jocurile CS', '2026-12-17 08:30:20+02', 'REDUCERI', NULL);
INSERT INTO django.videostore_evenimentpromotional (id_eveniment, titlu, descriere, data_ora_inceput, tip_eveniment, sediu_id) VALUES (4, 'Cum se joaca WW2', 'Iti aratam cum sa gandesti startegic', '2026-12-31 08:30:32+02', 'PREZENTARE', 3);
INSERT INTO django.videostore_evenimentpromotional (id_eveniment, titlu, descriere, data_ora_inceput, tip_eveniment, sediu_id) VALUES (5, 'Reduceri de Iarna', 'Ne bucuram impreuna de Zapada', '2026-12-17 08:31:46+02', 'REDUCERI', NULL);


--
-- Name: videostore_evenimentpromotional_id_eveniment_seq; Type: SEQUENCE SET; Schema: django; Owner: alex
--

SELECT pg_catalog.setval('django.videostore_evenimentpromotional_id_eveniment_seq', 5, true);


--
-- PostgreSQL database dump complete
--

--
-- PostgreSQL database dump
--

-- Dumped from database version 17.1
-- Dumped by pg_dump version 17.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: videostore_evenimentpromotional_jocuri; Type: TABLE DATA; Schema: django; Owner: alex
--

INSERT INTO django.videostore_evenimentpromotional_jocuri (id, evenimentpromotional_id, jocvideo_id) VALUES (1, 1, 1);
INSERT INTO django.videostore_evenimentpromotional_jocuri (id, evenimentpromotional_id, jocvideo_id) VALUES (2, 2, 7);
INSERT INTO django.videostore_evenimentpromotional_jocuri (id, evenimentpromotional_id, jocvideo_id) VALUES (3, 3, 1);
INSERT INTO django.videostore_evenimentpromotional_jocuri (id, evenimentpromotional_id, jocvideo_id) VALUES (4, 3, 2);
INSERT INTO django.videostore_evenimentpromotional_jocuri (id, evenimentpromotional_id, jocvideo_id) VALUES (5, 4, 8);
INSERT INTO django.videostore_evenimentpromotional_jocuri (id, evenimentpromotional_id, jocvideo_id) VALUES (6, 5, 9);
INSERT INTO django.videostore_evenimentpromotional_jocuri (id, evenimentpromotional_id, jocvideo_id) VALUES (7, 5, 5);
INSERT INTO django.videostore_evenimentpromotional_jocuri (id, evenimentpromotional_id, jocvideo_id) VALUES (8, 5, 6);


--
-- Name: videostore_evenimentpromotional_jocuri_id_seq; Type: SEQUENCE SET; Schema: django; Owner: alex
--

SELECT pg_catalog.setval('django.videostore_evenimentpromotional_jocuri_id_seq', 8, true);


--
-- PostgreSQL database dump complete
--

--
-- PostgreSQL database dump
--

-- Dumped from database version 17.1
-- Dumped by pg_dump version 17.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: videostore_jocvideo_parteneri; Type: TABLE DATA; Schema: django; Owner: alex
--

INSERT INTO django.videostore_jocvideo_parteneri (id, jocvideo_id, companiepartenera_id) VALUES (1, 1, 1);
INSERT INTO django.videostore_jocvideo_parteneri (id, jocvideo_id, companiepartenera_id) VALUES (2, 1, 2);
INSERT INTO django.videostore_jocvideo_parteneri (id, jocvideo_id, companiepartenera_id) VALUES (3, 2, 2);
INSERT INTO django.videostore_jocvideo_parteneri (id, jocvideo_id, companiepartenera_id) VALUES (4, 3, 1);
INSERT INTO django.videostore_jocvideo_parteneri (id, jocvideo_id, companiepartenera_id) VALUES (5, 3, 2);
INSERT INTO django.videostore_jocvideo_parteneri (id, jocvideo_id, companiepartenera_id) VALUES (6, 3, 3);
INSERT INTO django.videostore_jocvideo_parteneri (id, jocvideo_id, companiepartenera_id) VALUES (7, 3, 4);
INSERT INTO django.videostore_jocvideo_parteneri (id, jocvideo_id, companiepartenera_id) VALUES (8, 3, 5);
INSERT INTO django.videostore_jocvideo_parteneri (id, jocvideo_id, companiepartenera_id) VALUES (9, 6, 1);
INSERT INTO django.videostore_jocvideo_parteneri (id, jocvideo_id, companiepartenera_id) VALUES (10, 6, 5);


--
-- Name: videostore_jocvideo_parteneri_id_seq; Type: SEQUENCE SET; Schema: django; Owner: alex
--

SELECT pg_catalog.setval('django.videostore_jocvideo_parteneri_id_seq', 10, true);


--
-- PostgreSQL database dump complete
--

--
-- PostgreSQL database dump
--

-- Dumped from database version 17.1
-- Dumped by pg_dump version 17.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: videostore_jocvideo_platforme; Type: TABLE DATA; Schema: django; Owner: alex
--

INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (1, 1, 1);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (2, 2, 1);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (3, 3, 1);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (4, 3, 3);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (5, 3, 4);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (6, 3, 5);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (7, 4, 1);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (8, 4, 3);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (9, 4, 4);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (10, 4, 5);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (11, 5, 1);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (12, 5, 2);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (13, 6, 1);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (14, 6, 3);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (15, 6, 5);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (16, 7, 1);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (17, 8, 1);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (18, 8, 3);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (19, 8, 5);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (20, 9, 1);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (21, 10, 1);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (22, 10, 2);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (23, 12, 3);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (24, 12, 4);
INSERT INTO django.videostore_jocvideo_platforme (id, jocvideo_id, platforma_id) VALUES (25, 12, 5);


--
-- Name: videostore_jocvideo_platforme_id_seq; Type: SEQUENCE SET; Schema: django; Owner: alex
--

SELECT pg_catalog.setval('django.videostore_jocvideo_platforme_id_seq', 25, true);


--
-- PostgreSQL database dump complete
--

