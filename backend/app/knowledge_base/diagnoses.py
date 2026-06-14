"""
Knowledge Base: Daftar Diagnosa Kerusakan Motor Matic (K01–K14)
Mencakup nama kerusakan dan solusi penanganan awal.
"""

DIAGNOSES: dict[str, dict[str, str]] = {
    "K01": {
        "name": "V-belt Aus atau Retak",
        "solution": (
            "Segera ganti V-belt dengan yang baru sesuai spesifikasi motor. "
            "Jangan memaksakan berkendara karena V-belt yang putus mendadak dapat "
            "membuat motor berhenti total di jalan. Periksa juga kondisi roller dan "
            "komponen CVT lainnya saat penggantian. Interval penggantian V-belt "
            "umumnya setiap 20.000–25.000 km."
        ),
    },
    "K02": {
        "name": "Roller CVT Peyang atau Aus",
        "solution": (
            "Ganti seluruh set roller CVT dengan ukuran gram yang sesuai rekomendasi "
            "pabrik. Roller yang aus atau tidak seragam bobotnya akan menyebabkan "
            "akselerasi tidak merata. Bersihkan juga puli CVT dari kotoran dan kerak "
            "saat penggantian. Periksa kondisi V-belt sekaligus."
        ),
    },
    "K03": {
        "name": "Busi Lemah atau Mati",
        "solution": (
            "Lepas dan periksa kondisi busi: elektroda yang terbakar habis, retak, "
            "atau basah oli menandakan busi harus diganti. Gunakan busi dengan kode "
            "yang sesuai spesifikasi motor. Bersihkan juga kepala silinder dari "
            "kerak karbon jika ditemukan. Interval penggantian busi umumnya "
            "setiap 8.000–10.000 km."
        ),
    },
    "K04": {
        "name": "Aki (Baterai) Lemah atau Soak",
        "solution": (
            "Ukur tegangan aki menggunakan voltmeter: aki sehat menunjukkan 12.4–12.7 V "
            "saat mesin mati. Jika tegangan di bawah 11.5 V, aki perlu diganti. "
            "Coba charge terlebih dahulu jika aki masih relatif baru. Periksa juga "
            "kiprok (regulator rectifier) karena kiprok rusak bisa menyebabkan aki "
            "tidak terisi dengan baik."
        ),
    },
    "K05": {
        "name": "Kampas Ganda Habis",
        "solution": (
            "Ganti kampas ganda (clutch shoe) dengan yang baru. Kampas ganda yang "
            "habis menyebabkan getaran kasar dan selip saat akselerasi awal. "
            "Sekaligus periksa kondisi rumah kampas (clutch housing) — jika sudah "
            "terlalu oval akibat gesekan, rumah kampas juga perlu diganti untuk "
            "hasil optimal."
        ),
    },
    "K06": {
        "name": "Injektor Kotor atau Tersumbat",
        "solution": (
            "Lakukan pembersihan injektor menggunakan cairan injector cleaner atau "
            "bawa ke bengkel untuk ultrasonic cleaning. Gunakan bahan bakar "
            "berkualitas dan hindari membiarkan tangki hampir kosong terlalu lama. "
            "Reset ECU setelah pembersihan injektor. Jika sudah dibersihkan namun "
            "masalah berlanjut, injektor mungkin perlu diganti."
        ),
    },
    "K07": {
        "name": "Filter Udara Tersumbat",
        "solution": (
            "Lepas dan periksa filter udara. Jika kotor, bersihkan dengan cara "
            "mengetuknya perlahan atau semprot dengan kompresor (jangan cuci dengan "
            "air untuk filter kering). Filter yang sudah sangat kotor atau rusak "
            "harus diganti. Interval pembersihan filter udara umumnya setiap "
            "4.000–6.000 km dan penggantian setiap 12.000–16.000 km."
        ),
    },
    "K08": {
        "name": "Sensor Suhu Mesin (ECT) Rusak",
        "solution": (
            "Periksa sensor ECT (Engine Coolant Temperature) menggunakan scan tool "
            "atau multimeter. Sensor yang rusak akan memberikan data suhu yang salah "
            "ke ECU sehingga campuran bahan bakar menjadi tidak tepat. Ganti sensor "
            "ECT yang rusak. Pastikan juga konektor dan kabel sensor dalam kondisi baik "
            "dan tidak korosi."
        ),
    },
    "K09": {
        "name": "ECU Mengalami Gangguan",
        "solution": (
            "Bawa motor ke bengkel resmi untuk dilakukan diagnostic scan menggunakan "
            "alat khusus. Catat kode error (DTC) yang muncul di MIL. ECU kadang bisa "
            "diperbaiki dengan reset atau update firmware, namun jika rusak secara "
            "hardware harus diganti. Periksa juga seluruh konektor sensor sebelum "
            "memutuskan mengganti ECU."
        ),
    },
    "K10": {
        "name": "Karburator Vakum Bermasalah",
        "solution": (
            "Bersihkan karburator secara menyeluruh, terutama jet utama, pilot jet, "
            "dan jarum skep. Periksa kondisi diafragma vakum — jika ada lubang kecil "
            "sekalipun harus diganti karena akan menyebabkan kebocoran vakum. "
            "Setel ulang campuran bahan bakar dan posisi jarum skep setelah "
            "pembersihan."
        ),
    },
    "K11": {
        "name": "Blok CVT Bermasalah",
        "solution": (
            "Lakukan pemeriksaan menyeluruh pada blok CVT: periksa kondisi puli primer "
            "dan sekunder, per CVT, dan dudukan roller. Komponen yang aus atau retak "
            "harus diganti. Bersihkan seluruh area CVT dari debu rem dan kotoran. "
            "Disarankan untuk melakukan servis CVT lengkap di bengkel terpercaya."
        ),
    },
    "K12": {
        "name": "CDI Rusak atau Lemah",
        "solution": (
            "CDI (Capacitor Discharge Ignition) yang rusak menyebabkan pengapian tidak "
            "optimal. Periksa tegangan output CDI dan koil pengapian. Coba swap dengan "
            "CDI yang diketahui baik untuk diagnosa. Jika CDI terkonfirmasi rusak, "
            "ganti dengan CDI original atau aftermarket berkualitas sesuai tipe motor."
        ),
    },
    "K13": {
        "name": "Regulator Rectifier (Kiprok) Rusak",
        "solution": (
            "Ukur output tegangan kiprok saat mesin hidup di putaran menengah "
            "(sekitar 3.000 RPM): tegangan normal 13.5–14.5 V. Kiprok yang rusak bisa "
            "menyebabkan aki tidak terisi atau sebaliknya overcharge hingga merusak aki "
            "dan lampu. Ganti kiprok yang rusak dengan yang original. Periksa juga "
            "kabel-kabel kiprok dari kerusakan atau korosi."
        ),
    },
    "K14": {
        "name": "Sekering (Secker) Putus",
        "solution": (
            "Cari kotak sekering (biasanya di dekat aki) dan periksa seluruh sekering "
            "menggunakan multimeter atau test lamp. Ganti sekering yang putus dengan "
            "yang baru ber-ampere sama persis (jangan dilebihkan). Jika sekering putus "
            "berulang kali, ada korsleting di sistem kelistrikan yang harus segera "
            "ditelusuri dan diperbaiki sebelum menggantinya kembali."
        ),
    },
}