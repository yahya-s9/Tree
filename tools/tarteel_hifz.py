#!/usr/bin/env python3
"""Summarise a Tarteel data export into Yahya's "hifz" field in family.json.

Usage: python3 -I tools/tarteel_hifz.py <export>/data family.json

Only a summary is written (which ayahs were recited from memory, the current plans, and practice totals); the export
itself holds personal data (email, devices, every session and mistake) and stays out of this public repo.

An ayah counts as memorized when it was recited from memory: a memorization recitation in Tarteel's "detection" or
"test" mode (the text is hidden), or an off-platform recitation logged as memorization. "Follow along" recitations show
the text, so they don't count.
"""
import json, sys, collections

AYAHS = [7, 286, 200, 176, 120, 165, 206, 75, 129, 109, 123, 111, 43, 52, 99, 128, 111, 110, 98, 135, 112, 78, 118, 64, 77,
         227, 93, 88, 69, 60, 34, 30, 73, 54, 45, 83, 182, 88, 75, 85, 54, 53, 89, 59, 37, 35, 38, 29, 18, 45, 60, 49, 62, 55,
         78, 96, 29, 22, 24, 13, 14, 11, 11, 18, 12, 12, 30, 52, 52, 44, 28, 28, 20, 56, 40, 31, 50, 40, 46, 42, 29, 19, 36,
         25, 22, 17, 19, 26, 30, 20, 15, 21, 11, 8, 8, 19, 5, 8, 8, 11, 11, 8, 3, 9, 5, 4, 7, 3, 6, 3, 5, 4, 5, 6]
NAMES = """al-Fatiha الفاتحة|al-Baqara البقرة|Al Imran آل عمران|al-Nisa' النساء|al-Ma'ida المائدة|al-An'am الأنعام|al-A'raf الأعراف|
al-Anfal الأنفال|al-Tawba التوبة|Yunus يونس|Hud هود|Yusuf يوسف|al-Ra'd الرعد|Ibrahim إبراهيم|al-Hijr الحجر|al-Nahl النحل|
al-Isra' الإسراء|al-Kahf الكهف|Maryam مريم|Ta-Ha طه|al-Anbiya' الأنبياء|al-Hajj الحج|al-Mu'minun المؤمنون|al-Nur النور|
al-Furqan الفرقان|al-Shu'ara' الشعراء|al-Naml النمل|al-Qasas القصص|al-'Ankabut العنكبوت|al-Rum الروم|Luqman لقمان|
al-Sajda السجدة|al-Ahzab الأحزاب|Saba' سبأ|Fatir فاطر|Ya-Sin يس|al-Saffat الصافات|Sad ص|al-Zumar الزمر|Ghafir غافر|
Fussilat فصلت|al-Shura الشورى|al-Zukhruf الزخرف|al-Dukhan الدخان|al-Jathiya الجاثية|al-Ahqaf الأحقاف|Muhammad محمد|
al-Fath الفتح|al-Hujurat الحجرات|Qaf ق|al-Dhariyat الذاريات|al-Tur الطور|al-Najm النجم|al-Qamar القمر|al-Rahman الرحمن|
al-Waqi'a الواقعة|al-Hadid الحديد|al-Mujadala المجادلة|al-Hashr الحشر|al-Mumtahana الممتحنة|al-Saff الصف|al-Jumu'a الجمعة|
al-Munafiqun المنافقون|al-Taghabun التغابن|al-Talaq الطلاق|al-Tahrim التحريم|al-Mulk الملك|al-Qalam القلم|al-Haqqa الحاقة|
al-Ma'arij المعارج|Nuh نوح|al-Jinn الجن|al-Muzzammil المزمل|al-Muddaththir المدثر|al-Qiyama القيامة|al-Insan الإنسان|
al-Mursalat المرسلات|al-Naba' النبأ|al-Nazi'at النازعات|'Abasa عبس|al-Takwir التكوير|al-Infitar الانفطار|al-Mutaffifin المطففين|
al-Inshiqaq الانشقاق|al-Buruj البروج|al-Tariq الطارق|al-A'la الأعلى|al-Ghashiya الغاشية|al-Fajr الفجر|al-Balad البلد|
al-Shams الشمس|al-Layl الليل|al-Duha الضحى|al-Sharh الشرح|al-Tin التين|al-'Alaq العلق|al-Qadr القدر|al-Bayyina البينة|
al-Zalzala الزلزلة|al-'Adiyat العاديات|al-Qari'a القارعة|al-Takathur التكاثر|al-'Asr العصر|al-Humaza الهمزة|al-Fil الفيل|
Quraysh قريش|al-Ma'un الماعون|al-Kawthar الكوثر|al-Kafirun الكافرون|al-Nasr النصر|al-Masad المسد|al-Ikhlas الإخلاص|
al-Falaq الفلق|al-Nas الناس"""
NAMES = [n.strip().rsplit(" ", 1) for n in NAMES.replace("\n", "").split("|")]
assert len(AYAHS) == len(NAMES) == 114 and sum(AYAHS) == 6236
START = [0]
for a in AYAHS: START.append(START[-1] + a)

def surah_of(g):   # global ayah number (1..6236) -> (surah, ayah)
    for i in range(114):
        if START[i] < g <= START[i + 1]: return i + 1, g - START[i]

def ranges(nums):  # [1,2,3,7] -> "1-3,7"
    out, nums = [], sorted(nums)
    for n in nums:
        if out and n == out[-1][1] + 1: out[-1][1] = n
        else: out.append([n, n])
    return ",".join(f"{a}-{b}" if a != b else f"{a}" for a, b in out)

def main(data, family):
    sessions = json.load(open(f"{data}/sessions.json"))
    plans = json.load(open(f"{data}/goals_and_memorization_plans.json"))
    from_memory = [s for s in sessions if s.get("is_memorization") and
                   (s["session_type"] == "RECITE" and s["recitation_mode"] in ("DETECTION", "TEST") or s["session_type"] == "OFF_PLATFORM")]
    known = collections.defaultdict(set)
    for s in from_memory:
        for g in s.get("ayahs") or []:
            n, a = surah_of(g); known[n].add(a)
    practice = [s for s in sessions if s["session_type"] == "RECITE" and s.get("is_memorization")]
    days = sorted({s["started_at"][:10] for s in sessions})
    unit = {"Page": "page", "Ayah": "ayah", "Juz": "juz"}
    plan_out = []
    for p in plans:
        r = p["range"]; what = ("what's memorized" if p["action"] == "REVIEW" else "the whole Qur'an") if r["type"] == "TheQuran" else NAMES[r["id"] - 1][0] if r["type"] == "Surah" else p["name"]
        q = p["quantity"]; sch = p["schedule"]; per = {"Days": "day", "Weeks": "week"}.get(sch["type"], sch["type"].lower())
        per = per if sch["amount"] == 1 else f"{sch['amount']} {per}s"
        amount = f"all of it every {per}" if q["type"] == "AllOf" else \
            f"{q['amount']} {unit.get(q['unit'], q['unit'].lower())}{'s' if q['amount'] != 1 else ''} a {per}"
        plan_out.append({"action": p["action"].lower(), "what": what, "amount": amount, "since": p["created"][:10],
                         "rounds": len(p.get("iterations") or [])})
    hifz = {
        "source": "Tarteel", "since": days[0], "updated": days[-1],
        "surahs": [{"n": n, "name": NAMES[n - 1][0], "ar": NAMES[n - 1][1], "ayahs": AYAHS[n - 1], "known": ranges(a), "count": len(a)}
                   for n, a in sorted(known.items())],
        "plans": plan_out,
        "practice": {"recitations": len(practice), "hours": round(sum(s.get("duration_ms") or 0 for s in practice) / 3.6e6, 1),
                     "days": len({s["started_at"][:10] for s in practice})},
    }
    d = json.load(open(family))
    next(p for p in d if p["id"] == "yahya")["hifz"] = hifz
    open(family, "w").write("[\n" + ",\n".join("  " + json.dumps(p, ensure_ascii=False) for p in d) + "\n]\n")
    print(f"{sum(s['count'] for s in hifz['surahs'])} ayahs in {len(hifz['surahs'])} surahs, {hifz['since']} to {hifz['updated']}")

if __name__ == "__main__":
    main(*sys.argv[1:3])
