# Human: Fall Flat – Mac controller & split-screen fix

**[Türkçe](#türkçe)** · **[English](#english)**

On macOS (Steam), Human: Fall Flat often ignores gamepads: the controller only works on the
"press any key" screen, menus can't be navigated, and a second local player never joins.
This fix lets one player use **keyboard + mouse** and the other a **controller**, in
split-screen. Tested with an 8BitDo Ultimate 2 via Steam Input.

This repo contains **no game files**. The script edits your own copy, keeps a backup and
can undo itself.

---

## Türkçe

### Neden olmuyor?
1. Steam, kumandayı oyuna "Microsoft GamePad-1" adıyla tanıtıyor. Oyun ise eski adı
   ("Microsoft StreamingGamePad-1") bekliyor, bu yüzden kumandayı tanımıyor.
2. Steam'in bu oyun için önerdiği düzen kumandayı klavye ve fare gibi gösteriyor. Oyun
   da hiç kumanda görmüyor.
3. 2. oyuncu Start'a basılı tutarak katılıyor ama Start tuşu oyuna ulaşmıyor.

### Kurulum
1. Oyunu kapatın.
2. Terminal'i açın, bu repoyu indirdiğiniz klasöre geçin ve şunu çalıştırın:
   ```
   python3 hff_fix.py
   ```
   Mac "geliştirici araçlarını yükle" derse onaylayın, sonra komutu tekrar çalıştırın.
3. Steam'de **Human: Fall Flat → Özellikler → Kontrolcü** bölümünde Steam Input'u
   **Etkin** yapın.
4. Oyunu açın, kumandadaki **Steam/Home tuşu** ile Steam menüsünü açın. **Kontrolcü Düzeni → Şablonlar → Gamepad** seçip uygulayın.

### Oynarken
- 1. oyuncu klavye ve fareyle oynar.
- Ana menüde 2. oyuncu kumandada **Y (üçgen) tuşunu 2 saniye basılı tutar**.
  "Player 2 Joined!" yazısı çıkar.
- Bölümü başlatınca ekran ikiye bölünür.

### Geri alma
```
python3 hff_fix.py --restore
```
Ya da Steam'de **Özellikler → Yüklü Dosyalar → Oyun dosyalarının bütünlüğünü doğrula**
seçeneğini kullanın.

Oyun güncellenirse düzeltme silinebilir, betiği tekrar çalıştırmanız yeterli. Betik
oyunun değiştiğini fark ederse hiçbir şeye dokunmadan durur.

---

## English

### Why it breaks
1. Steam presents the controller to the game as "Microsoft GamePad-1", but the game's input
   library still looks for the old name ("Microsoft StreamingGamePad-1"), so it doesn't
   recognize it.
2. Steam's suggested layout for this game makes the controller act like keyboard and mouse,
   so the game sees no controller at all.
3. Player 2 joins by holding Start, but Start never reaches the game.

### Install
1. Quit the game.
2. Open Terminal, go to this repo's folder and run:
   ```
   python3 hff_fix.py
   ```
   If macOS offers to install developer tools, accept, then run it again.
3. In Steam, open **Human: Fall Flat → Properties → Controller** and set Steam Input to
   **Enabled**.
4. Start the game, open the Steam overlay (**Steam/Home button**), go to
   **Controller Layout → Templates → Gamepad** and apply it.

### Playing
- Player 1 uses keyboard and mouse.
- In the main menu, Player 2 **holds Y (Triangle) for 2 seconds** on the controller until
  "Player 2 Joined!" appears.
- Start a level and the screen splits.

### Undo
```
python3 hff_fix.py --restore
```
Or use Steam: **Properties → Installed Files → Verify integrity of game files**.

A game update may undo the fix. Just run the script again. If the game has changed, the
script stops without touching anything.

### Steam library in another location
```
python3 hff_fix.py "/path/to/Human Fall Flat/Human.app/Contents/Resources/Data/Managed/Assembly-CSharp.dll"
```

### What exactly is changed
Four small in-place edits in `Assembly-CSharp.dll`, listed in `PATCHES` in
[`hff_fix.py`](hff_fix.py):
- the expected controller name,
- a device-name filter (ignore the raw 8BitDo device),
- the player 2 join button (Start → Y),
- a duplicate-device check.

Each edit is applied only if the original bytes are found exactly once.

Not affiliated with No Brakes Games or Curve Games.
