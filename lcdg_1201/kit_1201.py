"""Kit de publication des 3 reels du 01/12/2026 (dossiers du 25/11) : un dossier par reel, dans l'ordre conseillé,
avec le 9:16, le 4:5 (recadré du 9:16), les couvertures, la publicité (9:16 et 4:5) et les légendes.
Plus de version LinkedIn depuis le 01/12/2026 (Romain).

    python kit_1201.py [dossier_du_kit]"""
import shutil
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

E = Path(__file__).resolve().parents[2] / "lcdg-reel" / "episodes"
KIT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Downloads" / "Kit_LCDG_reels_25-11"
REELS = [  # ordre conseillé : (dossier, épisode, slug, quand)
    ("1_Reel_Installation_Mobilis", "2026-11-25-installation-enquete-mobilis", "installation-enquete-mobilis",
     "en premier : les invitations à l'enquête partent jusqu'au 17 décembre, selon l'Ordre. Pas de publicité "
     "(sujet classé politique par Meta)."),
    ("2_Reel_Cholesterol_cibles_LDL", "2026-11-25-cholesterol-cibles-ldl", "cholesterol-cibles-ldl",
     "ensuite, en décembre, tant que la recommandation du 19 novembre est l'actualité ; puis en publicité."),
    ("3_Reel_Teleconsultation_suivi", "2026-11-25-teleconsultation-suivi-medecin-traitant",
     "teleconsultation-suivi-medecin-traitant", "dans la foulée ; puis en publicité."),
]


def crop45(src, dst):
    """Le 9:16 est composé pour le recadrage 4:5 du fil (zone sûre y 285-1635)."""
    if dst.exists() and dst.stat().st_mtime > src.stat().st_mtime:
        return
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-vf", "crop=1080:1350:0:285",
                    "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy", str(dst)], check=True)


KIT.mkdir(parents=True, exist_ok=True)
lisez = ["REELS LCDG À PUBLIER : DOSSIERS DU 25 NOVEMBRE 2026", "=" * 51, "",
         "Un dossier par reel, dans l'ordre conseillé :",
         "- Reel_9x16_Instagram_Facebook.mp4 et Reel_4x5_fil.mp4 (plus de version LinkedIn depuis le 01/12) ;",
         "- Couverture_9x16.jpg et Couverture_4x5.jpg ;",
         "- Publicite/ : la version courte (environ 46 s), en 9:16 et en 4:5 ;",
         "- Legendes.md : Instagram, Facebook, publicité Meta, lien de la bio et de la story ;",
         "- Extrait_voix_mots_difficiles.mp3 : les sigles et nombres à écouter avant de publier.",
         "",
         "Pour tous : étiquette « Info IA » (voix de synthèse) sur Instagram et Facebook.", ""]
for dossier, ep, slug, quand in REELS:
    d, dst = E / ep, KIT / dossier
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir()
    crop45(d / f"reel_{slug}.mp4", d / f"reel_{slug}_4x5.mp4")
    for a, b in ((f"reel_{slug}.mp4", "Reel_9x16_Instagram_Facebook.mp4"), (f"reel_{slug}_4x5.mp4", "Reel_4x5_fil.mp4"),
                 (f"couverture_{slug}.jpg", "Couverture_9x16.jpg"), (f"couverture_{slug}_4x5.jpg", "Couverture_4x5.jpg"),
                 ("legendes.md", "Legendes.md"),
                 ("final/extrait_voix_mots_difficiles.mp3", "Extrait_voix_mots_difficiles.mp3")):
        shutil.copyfile(d / a, dst / b)
    pub = E / f"{ep}-pub"
    if (pub / f"reel_{slug}-pub.mp4").exists():
        (dst / "Publicite").mkdir()
        crop45(pub / f"reel_{slug}-pub.mp4", pub / f"reel_{slug}-pub_4x5.mp4")
        shutil.copyfile(pub / f"reel_{slug}-pub.mp4", dst / "Publicite" / "Publicite_9x16.mp4")
        shutil.copyfile(pub / f"reel_{slug}-pub_4x5.mp4", dst / "Publicite" / "Publicite_4x5.mp4")
    titre = dossier.split("_", 1)[1].replace("_", " ")
    lisez += [titre, "-" * len(titre), f"Quand : {quand}", ""]
(KIT / "LISEZ-MOI.txt").write_text("\n".join(lisez), encoding="utf-8")
for f in sorted(KIT.rglob("*")):
    if f.is_file():
        print(f.relative_to(KIT), f"{f.stat().st_size / 1e6:.1f} Mo")
