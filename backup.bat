@ECHO OFF

IF EXIST fisier.sql DEL fisier.sql
SET PGPASSWORD=alex

ECHO Realizam procesarea tabelelor



(FOR %%t IN ("videostore_categorie" "videostore_dezvoltator" "videostore_platforma" "videostore_companiepartenera" "videostore_jocvideo" "videostore_dlc" "videostore_sediumagazin" "videostore_evenimentpromotional" 
                "videostore_evenimentpromotional_jocuri" "videostore_jocvideo_parteneri" "videostore_jocvideo_platforme") DO (
    ECHO Tabelul %%t

    pg_dump --column-inserts --data-only --inserts -h localhost -U alex -p 5432 -d dj2025 -t %%t >> fisier.sql
))

SET PGPASSWORD=
