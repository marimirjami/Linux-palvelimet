~ Viikko 6 – Docker, SearXNG ja virtuaalipalvelimet

Tehtävä A:
- Docker asennettu Ubuntu-palvelimelle.
- SearXNG käynnistetty Docker-kontissa.
- Kontin uudelleenkäynnistys määritetty automaattiseksi.
- SearXNG toimii Nginxin käänteisen välityspalvelimen kautta.
- Hakukone: http://193.166.24.23/salainenhakukone/

Tehtävä B:
- Suojattu verkkopalvelu
- DNS: srv008.dyn.oulu.net
- HTTPS käytössä.
- TCP-portti 443 avattu CSC Poutan Security Groupissa.
- Dokumenttihakemisto: /var/www/srv008

- Toinen virtuaalipalvelu
- DNS: fip-193-166-24-23.kaj.poutavm.fi
- HTTP käytössä.
- Oma HTML-sivu ja dokumenttihakemisto.
- Dokumenttihakemisto: /var/www/fip

Palvelin
- Ubuntu 22.04
- Nginx
- Docker
