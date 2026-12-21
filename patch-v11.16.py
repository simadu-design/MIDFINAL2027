src = "/sdcard/Download/index-v11.15-final.html"
dst = "/sdcard/Download/index-v11.16-final.html"

with open(src, "r", encoding="utf-8") as f:
    html = f.read()

html = html.replace("SIMADU DIGITAL INVITATION v11.15", "SIMADU DIGITAL INVITATION v11.16")

old_flag = "              autoScrollSpeed: 1\n            }"
new_flag = "              autoScrollSpeed: 1,\n              autoStartOnOpen: true\n            }"
if "autoStartOnOpen:" not in html and old_flag in html:
    html = html.replace(old_flag, new_flag, 1)

old_toggle = 'Tampilkan Label "Mode Tamu Terkunci"\n                </label>'
new_toggle = old_toggle + '\n                <label style="display:inline-flex;align-items:center;gap:6px;margin:0;cursor:pointer;">\n                  <input type="checkbox" ${d.autoStartOnOpen !== false ? "checked" : ""} onchange="updateInvField(\'autoStartOnOpen\', this.checked);renderApp();" style="width:auto;" /> Auto Musik + Auto Scroll Saat Klik Buka Undangan\n                </label>'
if "Auto Musik + Auto Scroll Saat Klik Buka Undangan" not in html and old_toggle in html:
    html = html.replace(old_toggle, new_toggle, 1)

anchor = 'sBtn.textContent = "⏹ Stop Scroll";\n                }\n              });\n            }'
patch = anchor + """

            const autoStartEnabled = ${JSON.stringify(d.autoStartOnOpen !== false)};
            let autoStarted = false;
            function startMusicAndScroll() {
              if (!autoStartEnabled || autoStarted) return;
              autoStarted = true;
              if (mBtn && ytId && !playing) { try { mBtn.click(); } catch (_) {} }
              if (sBtn && !scrollTimer) { try { sBtn.click(); } catch (_) {} }
            }
            const openBtn = document.querySelector('a[href="#salam"], .btn-open, [data-open-invitation]');
            if (openBtn) openBtn.addEventListener("click", () => setTimeout(startMusicAndScroll, 150));
            document.addEventListener("pointerdown", function onFirstGesture(ev) {
              if (!autoStartEnabled || autoStarted) return;
              if (ev && ev.target && ev.target.closest && ev.target.closest("#simaduFloatingDock")) return;
              startMusicAndScroll();
              document.removeEventListener("pointerdown", onFirstGesture);
            }, { passive: true });"""
if "const autoStartEnabled =" not in html and anchor in html:
    html = html.replace(anchor, patch, 1)

with open(dst, "w", encoding="utf-8") as f:
    f.write(html)

print("OK ->", dst)
