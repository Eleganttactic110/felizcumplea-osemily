import os
import webbrowser

archivo_html = "index.html"

html = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>🌹Feliz Cumpleaños Emily🌹</title>
  <style>
    body {
      margin: 0;
      font-family: Arial, sans-serif;
      text-align: center;
      position: relative;
    }
    body::before {
      content: "";
      position: fixed;
      top: 0; left: 0; right: 0; bottom: 0;
      background: url('https://i.makeagif.com/media/2-14-2021/MAfEOC.gif') center center fixed;
      background-size: cover;
      opacity: 0.35;
      z-index: -1;
    }
    .corner {
      position: fixed;
      width: 100px;
      height: 100px;
      z-index: 10;
    }
    .top-left { top: 10px; left: 10px; }
    .top-right { top: 10px; right: 10px; }
    .bottom-left { bottom: 10px; left: 10px; }
    .bottom-right { bottom: 10px; right: 10px; }

    .back-button {
      position: fixed;
      top: 15px;
      left: 110px;
      background-color: #ff6699;
      color: white;
      padding: 8px 14px;
      border: none;
      border-radius: 6px;
      cursor: pointer;
      font-weight: bold;
      z-index: 9;
    }

    h1 {
      margin-top: 80px;
      color: #cc3366;
      font-size: 2.5em;
      text-shadow: 1px 1px 2px #fff;
    }

    .phrase {
      font-size: 1.2em;
      color: #000;
      background-color: transparent;
      display: inline;
      padding: 0;
      border-radius: 0;
    }

    .envelope {
      width: 150px;
      margin-top: 25px;
      cursor: pointer;
    }

    .menu {
      display: none;
      margin-top: 30px;
    }

    .menu-item {
      display: inline-block;
      margin: 10px 30px;
      text-align: center;
    }

    .menu-item img {
      width: 120px;
      cursor: pointer;
    }

    .menu-item span {
      display: block;
      margin-top: 8px;
      font-weight: bold;
      color: #cc3366;
    }

    .section {
      display: none;
      position: relative;
      margin: 40px auto;
      padding: 20px;
      background: rgba(255,255,255,0.9);
      border-radius: 10px;
      max-width: 600px;
      color: #000;
      box-shadow: 0 0 10px rgba(0,0,0,0.1);
      z-index: 1;
    }

    .side-img {
      position: absolute;
      width: 160px;
      top: 50%;
      transform: translateY(-50%);
      z-index: 0;
    }

    .section#video .side-img.left,
    .section#carta .side-img.left,
    .section#acrostico .side-img.left { left: -180px; }

    .section#video .side-img.right,
    .section#carta .side-img.right,
    .section#acrostico .side-img.right { right: -180px; }

    @media (max-width: 600px) {
      .side-img { display: none; }
    }

    video {
      width: 100%;
      border-radius: 10px;
    }
  </style>
</head>
<body>
  <button class="back-button" onclick="goBack()">Regresar</button>

  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner top-left" /></a>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner top-right" /></a>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner bottom-left" /></a>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner bottom-right" /></a>

  <h1>🌹Querida Emily, Feliz Cumpleaños y Feliz Vida🌹</h1>
  <p><strong>❤Gracias por ser una mujer maravillosa que ilumina la vida de todos los que te conocemos, sigue adelante luchando por tus sueños y nunca olvides que hay personas que te queremos y apoyamos siempre, nunca olvides lo valiosa y talentosa que eres y que nunca estas sola, ahi estaré siempre queme lo permitas y me necesites❤</div>
  <br />
  <p><strong>🌹Porfavor da clic en la "ROSA" para empezar🌹</strong></p>
  <br />
  <img src="https://i.pinimg.com/originals/a0/5a/cf/a05acf4dc41f3d94dea2703003c29359.gif" class="envelope" onclick="document.getElementById('menu').style.display='block'" />
  
  <p>🌹Ninguna flor se compara con tu belleza que tienes tanto en tu interior como en el exterior, porque ser una buena persona es lo mas importante asi como tu eres, llena de valores y principios, nadie se compara contigo como tu no hay dos y eso te hace aun mas valiosa. Asi mismo te pido perdón y espero te guste este detalle🌹</p>
  <div id="menu" class="menu">
    <p><strong>Porfavor da clic en cada imagen para abrir tu sorpresa 🎁, el contenido se vera debajo de cada imagen</strong></p>
    <p>💌1.El primero es una carta la cual te pido la leas detenidamente y te pido porfavor me digas que piensas de ella 💌</p>
    <p>🎶2.Es el video de una canción la cual te la dedico🎶</p>
    <p>🌹3.Es una sopresa o bueno un poema corto de mi autoria que espero te guste🌹</p>
    <div class="menu-item">
      <img src="https://i.pinimg.com/originals/ca/7c/7a/ca7c7a089784e8f02ca4d81d9ae008ab.gif" onclick="show('carta')" />
      <span>Carta</span>
    </div>
    <div class="menu-item">
      <img src="https://media4.giphy.com/media/v1.Y2lkPTZjMDliOTUycncwaXFtYWIxa3MybnA1N3JzYTVweWR6d2JuMWp0bG91M2RrazFuayZlcD12MV9naWZzX3NlYXJjaCZjdD1n/mcsPU3SkKrYDdW3aAU/source.gif" onclick="show('video')" />
      <span>Video</span>
    </div>
    <div class="menu-item">
      <img src="https://i.pinimg.com/originals/21/ff/f6/21fff6cddb4f2fe9744b3b4fecd1f141.gif" onclick="show('acrostico')" />
      <span>Sorpresa</span>
    </div>
  </div>

  <div id="carta" class="section">
    <img src="https://gifs.org.es/gifs/2022/11/cantando-cumple-feliz.gif" class="side-img left">
    <img src="https://media.tenor.com/JlLG6zqa1yYAAAAM/meper-donas.gif" class="side-img right">
    <h2>💌 Carta para Emily 💌</h2>
    <p>Querida Emily,<br />Hoy es tu cumpleaños, y aunque no sabía si escribirte era lo correcto, decidí hacerlo porque no quería dejar pasar la oportunidad de expresarte lo que siento. Esta carta tiene dos propósitos: el primero, y más importante, es felicitarte. Deseo de corazón que tengas un día lleno de alegría, rodeada de personas que te quieren, y que la vida te siga regalando momentos hermosos. Eres una mujer increíble: inteligente, fuerte, hermosa y llena de luz. Mereces todo lo bueno que el mundo tiene para ofrecerte.

El segundo propósito es agradecerte. Gracias por los momentos que compartimos, por tu tiempo, tu alegría, y por haberme permitido conocerte. Fueron semanas que guardaré con cariño, porque me enseñaron mucho. También quiero pedirte disculpas si en algún momento te hice sentir incómoda o si fui insistente tratando de ganarme tu cariño. Nunca fue mi intención molestarte, y reconozco que no siempre fui paciente ni supe manejar bien mis emociones.

Sé que mereces paz, claridad y respeto, y por eso quiero decirte que no voy a seguir insistiendo si no lo deseas. Pero si en algún momento tú lo permites, me encantaría poder hablar contigo con calma y tratar de arreglar las cosas. No para volver al pasado, sino para sanar lo que se pueda y dejar espacio a lo que sea que la vida decida. Si no es posible, lo entiendo y lo respeto profundamente.

Me enamoré de ti desde el primer mensaje, con la ilusión de construir algo bonito, pero entiendo que las cosas no siempre salen como uno espera. Aun así, me quedo con lo bueno, y con el deseo sincero de que seas feliz.

Gracias por todo, Emily. Te deseo lo mejor en cada paso que des. Y aunque esta carta también sea una despedida, quiero que sepas que te admiro, te respeto, y te llevo con cariño.

Feliz cumpleaños Melegim.
</p>
  <br />Att: Anthony.R</p> 
  </div>

  <div id="video" class="section">
    <img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQnzQ4xU601mfDS5ZGr5BceDPZa-kDj8t2CIg&s" class="side-img left">
    <img src="https://gifs.org.es/gifs/2022/10/feliz-cumple-tarta-animada.gif" class="side-img right">
    <h2>🎶Canción🎶</h2>
    <video controls>
      <source src="mi_video.mp4" type="video/mp4" />
      Tu navegador no admite la reproducción de video.
    </video>
    <p><br /> 🎶🌹Emily, esta canción te la dedico porque desde que te conocí sentí que por fin encontré a alguien que realmente valía la pena esperar. Me cautivaste con tu forma de ser, tu belleza y tu autenticidad, y aunque sé que no todo ha sido fácil entre nosotros, esta canción expresa lo que muchas veces no supe decirte. 
    Si el ritmo no es de tu agrado, solo te pido que escuches la letra con atención, porque ahí está el mensaje que quiero transmitirte. Gracias por existir.🌹🎶</div>

  <div id="acrostico" class="section">
    <img src="https://img1.picmix.com/output/pic/normal/5/3/1/4/6084135_f9ab9.gif" class="side-img left">
    <img src="https://i.pinimg.com/originals/7f/3c/bb/7f3cbb89a91d158168ab89594825e375.gif" class="side-img right">
    <h2> Acróstico - 🌹 Emily 🌹</h2>
    <p style="text-align: left;">
      <strong>💌E</strong> - Eres luz que brilla incluso en los días grises,<br /> 
      <strong>💌M</strong> - Mil razones tengo para admirarte sin medida,<br /> 
      <strong>💌I</strong> - Inspiras ternura, fuerza y alegría compartida,<br /> 
      <strong>💌L</strong> - La vida contigo se vuelve más bonita,<br /> 
      <strong>💌Y</strong> - Y cada instante a tu lado se convierte en poesía. 💌 </p>
      <p>🌹Te deseo lo mejor en este nuevo año de vida que cumples que sea lleno de bendiciones y exitos para ti y tu familia, te quiero mucho y espero te haya gustado este detalle🌹</p>
    </p>
  </div>

  <script>
    function show(id) {
      document.querySelectorAll('.section').forEach(el => el.style.display = 'none');
      document.getElementById(id).style.display = 'block';
    }
    function goBack() {
      document.querySelectorAll('.section').forEach(el => el.style.display = 'none');
      document.getElementById('menu').style.display = 'none';
    }
  </script>
</body>
</html>
"""

with open(archivo_html, "w", encoding="utf-8") as f:
    f.write(html)

webbrowser.open("file://" + os.path.abspath(archivo_html))

print("✅ Página completamente actualizada con video local, acróstico alineado, títulos del menú y estilo refinado.")
