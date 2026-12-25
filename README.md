<img src="./art/court.svg" width="100%" alt="Pushpraj · Full-stack development and computer vision · TypeScript, Python and Java">

I build software that helps people see patterns in data. My projects range from tracking a badminton player’s racket arm to mapping the streets where civic reports pile up.

[![Portfolio checks](https://github.com/Pushpraj5732/Pushpraj5732/actions/workflows/portfolio.yml/badge.svg)](https://github.com/Pushpraj5732/Pushpraj5732/actions/workflows/portfolio.yml) [![Scanner checks](https://github.com/Pushpraj5732/QuantFlow/actions/workflows/scanner.yml/badge.svg)](https://github.com/Pushpraj5732/QuantFlow/actions/workflows/scanner.yml)

## Selected work

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Pushpraj5732/robo"><img src="./art/smash.svg" width="100%" alt="EKAGRATA"></a>

**Badminton motion analysis**

A webcam tracks body landmarks while a wearable sensor measures arm rotation. The system scores each smash and animates a 3D player in Blender.

`Python` `MediaPipe` `ESP32` `Blender`

[Run the camera demo](https://github.com/Pushpraj5732/robo/tree/main/ekagrata1) · [Motion analysis](https://github.com/Pushpraj5732/robo/tree/main/ekagrata1/src)

</td>
<td width="50%" valign="top">
<a href="https://github.com/Pushpraj5732/QuantFlow"><img src="./art/markets.svg" width="100%" alt="QuantFlow"></a>

**Market snapshot explorer**

Compare sector returns, count advancing stocks and spot unusual volume. The dashboard processes your CSV locally in the browser.

`JavaScript` `HTML` `CSS` `CSV`

[Try the sample data](https://github.com/Pushpraj5732/QuantFlow#try-the-demo) · [Scanner tests](https://github.com/Pushpraj5732/QuantFlow/blob/main/scanner.test.js)

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Pushpraj5732/civicfix"><img src="./art/map.svg" width="100%" alt="CivicFix"></a>

**Neighborhood issue reporting**

Residents can attach a photo and location to a report, then follow its progress. A heatmap shows where issues cluster.

`React` `Leaflet` `Python`

[Map interface](https://github.com/Pushpraj5732/civicfix/tree/main/src) · [Image verification](https://github.com/Pushpraj5732/civicfix/tree/main/ai-service)

</td>
<td width="50%" valign="top">
<a href="https://github.com/Pushpraj5732/seo-tracker"><img src="./art/search.svg" width="100%" alt="SEO Tracker"></a>

**Keyword ranking history**

Scheduled checks collect search rankings. The dashboard shows how keywords move over time and helps identify pages to investigate.

`TypeScript` `Express` `MongoDB`

[Dashboard](https://github.com/Pushpraj5732/seo-tracker/tree/main/frontend) · [Scheduled checks](https://github.com/Pushpraj5732/seo-tracker/tree/main/server/cron)

</td>
</tr>
</table>

## Inside EKAGRATA

**How do you measure a fast swing when the camera loses sight of the arm?**

The webcam gives me a view of the whole body. An orientation sensor on the racket arm adds a second view of the swing. I combine those signals to estimate joint angles, then send the result to Blender. The camera-only mode lets you explore the project without buying a sensor.

[Sensor firmware](https://github.com/Pushpraj5732/robo/tree/main/ekagrata1/firmware) → [Python processing](https://github.com/Pushpraj5732/robo/tree/main/ekagrata1/src) → [Blender receiver](https://github.com/Pushpraj5732/robo/tree/main/ekagrata1/blender)

## What I’m testing

I’m studying how well reinforcement learning holds up when starting conditions change. In one offline experiment, I found that the same variable controlled both starting health and distance. Separating them let me test low-health decisions at all five distances.
