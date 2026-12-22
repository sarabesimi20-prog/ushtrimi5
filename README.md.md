---

## 5. Animacionet ne Python

Ne Python eshte realizuar animacioni i personazhit me dy gjendje:

- `Idle` – personazhi qendron ne vend.
- `Walking` – personazhi leviz majtas dhe djathtas.

Kalimi ndermjet animacioneve behet automatikisht ne varesi te tastit te shtypur.

Personazhi ndryshon drejtimin sipas tastit te perdorur.

## 6. Animacionet ne Unity C#

Ne Unity eshte realizuar kalimi ndermjet animacioneve `Idle` dhe `Walk` permes Animator.

Eshte perdorur parametri `Speed` per kontrollimin e kalimit ndermjet gjendjeve.

- Kur Speed = 0, aktivizohet Idle.
- Kur Speed > 0, aktivizohet Walk.

## 7. Modelet dhe efektet 3D

Ne skene eshte importuar nje model 3D ne formatin FBX.

Gjithashtu jane realizuar:

- Material metalik per objektin 3D.
- Efekti i tymit mbi zjarr duke perdorur Particle System.
- Ndryshimi gradual i intensitetit te drites me `Mathf.PerlinNoise`.
- Perdorimi i `Mathf.Lerp` per ndryshimin e bute te ndricimit.

## 8. Draw Calls dhe Performanca

Numri i Draw Calls eshte kontrolluar permes dritares Stats ne Unity.

| Gjendja | Draw Calls (Batches) |
|---|---|
| Para shtimit te grimcave | [43] |
| Pas shtimit te grimcave |

### Analiza e performances

Shtimi i grimcave te tymit mund te ndikoje ne numrin e Draw Calls dhe ne performancen e lojes.

Efekti real varet nga numri i grimcave, materiali dhe menyra e renderimit.

## 9. Perfundimi

Gjate ketij ushtrimi jane realizuar animacionet e personazhit ne Python dhe Unity C#, importimi i modeleve 3D, materialet metalike, efektet e grimcave dhe ndricimi dinamik.

U perdoren Animator, Particle System, Mathf.PerlinNoise dhe Time.deltaTime per realizimin e funksionaliteteve te kerkuara.