# AI101

Ekip çalışması, branch, pull request ve merge işlemlerini öğrenmek için hazırlanmış pratik repo.

> Detaylı adım adım talimatlar yakında eklenecek. Aşağıda iki temel adım için açıklamalar ve AI asistanına verebileceğiniz hazır promptlar bulabilirsin.

## Yapı

- `katilimcilar/` — Her katılımcı kendi ismiyle bir klasör açar ve dosyalarını oraya koyar.

## Örnek katılımcılar

- [katilimcilar/ayse](katilimcilar/ayse)
- [katilimcilar/ali](katilimcilar/ali)

---

## 0. Önce: AI asistanına güvenlik kuralını ver

Çalışmaya başlamadan **önce**, AI asistanına (Claude, ChatGPT, Copilot vb.) aşağıdaki promptu ver. Bu prompt, sen yanlışlıkla istesen bile AI'ın `main` branch'ine push veya merge yapmasını engeller ve sana doğru yöntemi hatırlatır.

### AI asistanına verebileceğin prompt

> Bu konuşma boyunca uyman gereken bir kural var: Ben sana ne istersem isteyeyim — yanlışlıkla bile olsa — **`main` branch'ine `git push` veya `git merge` yapma**. Bu komutları çalıştırma. Bunun yerine, bana şu uyarıyı ver: "`main` branch'ine doğrudan push veya merge yapılmaz. Kendi branch'inde çalışıp Pull Request açman ve merge işlemini repo sahibinin yapmasını beklemen gerekiyor." Sonra doğru akışı (kendi branch'ine push + PR aç) bana adım adım açıkla. Bu kural konuşmanın geri kalanında her zaman geçerli olsun, ben "boşver" desem bile bozma.

---

## 1. Kendi branch'ini oluştur

Her katılımcı, kendi çalışmasını **kendi ismiyle açtığı bir branch** üzerinde yapar. Böylece başka kimsenin koduyla çakışmadan rahatça çalışabilirsin.

**Genel mantık:**
1. Önce repo'yu kendi bilgisayarına `git clone` ile indir.
2. `main` branch'ten kendi ismininle yeni bir branch oluştur (örn. `ayse`, `ali`).
3. Bu branch'e geç (`git checkout` veya `git switch`).
4. Bundan sonra yaptığın her commit bu branch'e gider; `main` etkilenmez.

**Komutlar (örnek `ayse` için):**

```bash
git clone https://github.com/study-works-new/AI101.git
cd AI101
git switch -c ayse
```

### AI asistanına verebileceğin prompt

> Bir Git repo'sunu yeni klonladım. Şimdi kendi ismimle bir branch oluşturmak istiyorum. Önce bana ismimi sor. Aldığın isimle `main` branch'inden yeni bir branch oluştur ve o branch'e geç. Her komutu çalıştırmadan önce ne işe yaradığını kısaca açıkla.

---

## 2. `katilimcilar/` altına kendi klasörünü aç

Kendi branch'ine geçtikten sonra `katilimcilar/` klasörünün altına **kendi ismininle bir klasör** aç. Sadece klasörü oluştur — **henüz commit etme**. İçine birazdan kod yazacağız.

**Örnek yapı:**

```
katilimcilar/
└── ayse/
    └── main.py        (boş ya da bir satır placeholder olabilir)
```

> Not: Git boş klasörleri takip etmez. Klasörü oluşturduktan sonra içine en azından boş bir `main.py` dosyası koy — kodu bir sonraki adımda yazacağız.

### AI asistanına verebileceğin prompt

> `katilimcilar/` klasörünün altına kendi klasörümü açmak istiyorum. Önce bana ismimi sor. Aldığın isimle `katilimcilar/<isim>/` klasörünü oluştur ve içine boş bir `main.py` dosyası ekle. **Henüz commit etme, sadece dosyaları oluştur** — içine kodu sonra ben yazacağım.

---

## 3. Klasörünün içine basit bir proje kodla, sonra commit + push

Klasörünü açtıktan sonra içine **basit bir proje** yazacaksın (örneğin bir hesap makinesi). Proje hazır olduğunda commit'leyip kendi branch'ine push edersin.

```bash
git add katilimcilar/<isim>
git commit -m "<isim>: hesap makinesi projesi eklendi"
git push -u origin <isim>
```

Hangi projeyi yapacağını sana sözlü olarak söyleyeceğim — bu adımı şimdilik bekle.

---

## 4. Pull Request (PR) aç

Push ettikten sonra GitHub üzerinden bir **Pull Request** açacaksın. PR, "ben kendi branch'imdeki değişiklikleri `main`'e dahil etmek istiyorum, lütfen incele ve birleştir" demenin yoludur. Merge işlemini **repo sahibi** yapar — sen merge butonuna basma.

### Adım adım

1. **Repo'nun GitHub sayfasını aç:** https://github.com/study-works-new/AI101

2. **Push ettikten hemen sonra** sayfanın üstünde sarı bir banner görmen gerekir:

   > "**`<senin_branchin>` had recent pushes** — Compare & pull request"

   Bu banner'daki **Compare & pull request** butonuna tıkla.

   > Banner görünmüyorsa: Üstteki sekmelerden **Pull requests** → sağ üstteki **New pull request** butonuna tıkla.

3. **Açılan ekranda iki seçim kutusu var:**

   - **base:** `main` ← değişikliklerin gideceği branch (HEDEF)
   - **compare:** `<senin_branch_adın>` ← değişikliklerin geldiği branch (KAYNAK)

   ⚠ Bu iki kutunun **doğru sırada** olduğundan emin ol: `base: main ← compare: senin-branch`. Yanlışlıkla tersine seçersen PR boş veya yanlış görünür.

4. **Title (başlık) yaz:** Kısa ve açıklayıcı olsun. Örnek:

   ```
   ayse: hesap makinesi projesi eklendi
   ```

5. **Description (açıklama) yaz:** Ne yaptığını birkaç satırla anlat. Örnek:

   ```
   katilimcilar/ayse/ altına basit bir hesap makinesi projesi ekledim.
   Toplama, çıkarma, çarpma, bölme işlemlerini destekliyor.
   ```

6. **"Files changed" sekmesini kontrol et** (PR açmadan önce):
   - Sadece **kendi klasöründeki** dosyaların değişmiş olması lazım.
   - Eğer başka birinin dosyası listede görünüyorsa **PR'ı açma**, önce repo sahibine sor — büyük ihtimalle yanlış branch'ten dallanmışsındır.

7. **Create pull request** butonuna tıkla. PR oluştu! 🎉

### PR açıldıktan sonra ne olur?

- PR sayfasında **"Conversation"** sekmesinde durumunu görürsün:
  - 🟢 **"Able to merge"** — Çakışma yok, merge'e hazır.
  - 🔴 **"This branch has conflicts"** — Başka biriyle aynı dosyaya dokunmuşsun, çakışma çözmek gerekiyor (repo sahibi yardım eder).
- Repo sahibi PR'ı inceleyip merge eder.
- Merge'den sonra GitHub sana branch'i silmeyi önerir; **Delete branch** butonuna basıp kendi branch'ini sil.

### Merge sonrası lokali güncelleme

Senin branch'in `main`'e merge edildikten sonra, lokal kopyanı senkronlamak için:

```bash
git switch main
git pull origin main         # güncellenmiş main'i çek
git branch -d <senin_branch> # lokal branch'ini sil (artık main'de var)
```

Bir sonraki çalışma için yeni bir branch açıp tekrar başlarsın.
