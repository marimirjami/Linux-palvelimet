# Viikko 5 – Tekoälychat ja CI/CD

Sovelluksen osoite:
http://193.166.24.23/viikko5/

Terveystarkistus:
http://193.166.24.23/viikko5/health

~ Sovelluksen rakenne ja toiminta

- Python ja Flask: verkkosovelluksen toteutus.
- Gunicorn: Flask-sovelluksen tuotantopalvelin.
- Ollama: paikallisen kielimallin suorittaminen.
- smollm2:360m: käytetty tekoälymalli. (hidas AI, ei toimi suomenkieltä hyvin)
- MariaDB: keskusteluviestien tallentaminen.
- Nginx: verkkoliikenteen välittäminen sovellukselle.
- GitHub Actions: automaattinen testaus ja käyttöönotto.

~ Tiedon kulku

1. Käyttäjä lähettää viestin selaimessa.
2. Nginx välittää pyynnön Gunicorn-palvelimelle.
3. Flask tallentaa käyttäjän viestin MariaDB-tietokantaan.
4. Flask lähettää keskustelun Ollama-palvelulle.
5. Ollama muodostaa vastauksen paikallisella kielimallilla.
6. Flask tallentaa tekoälyn vastauksen tietokantaan.
7. Keskustelu näytetään käyttäjälle selaimessa.

~ Tietokanta ja keskusteluhistoria

Sovellus käyttää omaa MariaDB-tietokantaa:

- Tietokanta: viikko5_chat
- Tietokantakäyttäjä: viikko5_app
- Taulu: messages

~ Sovelluksen ja Ollaman verkkoliikenne on rajattu paikalliselle palvelimelle:

- Gunicorn: `127.0.0.1:8002`
- Ollama: `127.0.0.1:11434`

Nginx vastaanottaa ulkoiset HTTP-pyynnöt ja välittää ne sovellukselle.

GitHub Actions käyttää erillistä SSH-avainta palvelimelle kirjautumiseen. Palvelimen julkinen avain tarkistetaan `known_hosts`-tiedoston avulla.

GitHubin suoritusympäristön IP-osoitteet voivat vaihtua. Siksi GitHub Actions -yhteyden salliminen kiinteällä IP-osoitelistalla vaatisi erillisen ratkaisun tai palomuurisääntöjen päivittämistä.


~ Sovelluksessa käytetään paikallista 'smollm2:360m'-kielimallia.

Mallin koko on noin 725 MB.
Palvelimen resurssit:
- 2 prosessoriydintä
- Noin 2 GB RAM-muistia
- 4 GB swap-muistia
AI hidastaa, ei anna nopeata vastausta.

~  CI/CD-putki
1. Ladataan GitHub-repositorion sisältö.
2. Otetaan käyttöön Python 3.10.
3. Asennetaan projektin riippuvuudet.
4. Suoritetaan Ruff-koodintarkistus.
5. Suoritetaan Pytest-testit.


~ CD
1. Muodostetaan SSH-yhteys palvelimelle.
2. Kopioidaan sovelluksen tiedostot palvelimelle.
3. Asennetaan Python-riippuvuudet.
4. Päivitetään systemd-palvelun asetukset.
5. Päivitetään Nginx-asetukset.
6. Tarkistetaan Nginx-asetusten syntaksi.
7. Ladataan Nginx-asetukset uudelleen.
8. Käynnistetään Week 5 -sovelluspalvelu uudelleen.
9. Tarkistetaan terveystarkistuksen avulla sovelluksen toiminta ja julkaistun Git-commitin tunniste.

GitHub-repositorion salaisuuksissa laitettiin seuraavia muuttujia:

- 'DEPLOY_HOST'
- 'DEPLOY_USER'
- 'DEPLOY_SSH_KEY'
- 'DEPLOY_KNOWN_HOSTS'
