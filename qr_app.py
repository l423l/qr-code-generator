# QR Code Generator
import qrcode
from tkinter import *
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk

# --- Translations ---
LANG = {
    "en": {
        "app_title": "QR Code Generator",
        "enter_text": "Enter text or URL:",
        "generate": "Generate QR",
        "save_png": "Save PNG",
        "success": "Success",
        "saved_as": "QR saved as:\n{path}",
        "error": "Error",
        "empty": "Please enter a URL or text!",
        "preview": "Preview",
        "lang": "Language",
        "en": "English",
        "tr": "Turkish",
        "save_dialog_title": "Save QR Code",
        "png_files": "PNG files",
    },
    "tr": {
        "app_title": "QR Kod Oluşturucu",
        "enter_text": "Metin veya URL girin:",
        "generate": "QR Oluştur",
        "save_png": "PNG Kaydet",
        "success": "Başarılı",
        "saved_as": "QR şu adla kaydedildi:\n{path}",
        "error": "Hata",
        "empty": "Lütfen bir URL veya metin girin!",
        "preview": "Önizleme",
        "lang": "Dil",
        "en": "İngilizce",
        "tr": "Türkçe",
        "save_dialog_title": "QR Kodu Kaydet",
        "png_files": "PNG dosyaları",
    },
}

current_lang = "en"
def t(key): return LANG[current_lang][key]

# --- App state ---
qr_img_pil = None    # PIL image
qr_img_tk = None     # Tk image ref

def generate_qr():
    global qr_img_pil, qr_img_tk
    data = entry.get().strip()
    if not data:
        messagebox.showerror(t("error"), t("empty"))
        return

    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(data)
    qr.make(fit=True)
    qr_img_pil = qr.make_image(fill_color="black", back_color="white").convert("RGB")

    # Preview (scaled)
    preview = qr_img_pil.copy()
    preview.thumbnail((220, 220))
    qr_img_tk = ImageTk.PhotoImage(preview)
    preview_label.configure(image=qr_img_tk)
    preview_label.image = qr_img_tk  # keep ref

    # Set frame title using text=
    preview_frame.config(text=t("preview"))

def save_png():
    if qr_img_pil is None:
        generate_qr()
        if qr_img_pil is None:
            return
    file_path = filedialog.asksaveasfilename(
        title=t("save_dialog_title"),
        defaultextension=".png",
        filetypes=[(t("png_files"), "*.png")]
    )
    if file_path:
        qr_img_pil.save(file_path, format="PNG")
        messagebox.showinfo(t("success"), t("saved_as").format(path=file_path))

def set_language(lang_code):
    global current_lang
    current_lang = lang_code
    apply_language()

def apply_language():
    root.title(t("app_title"))
    lbl_input.config(text=t("enter_text"))
    btn_generate.config(text=t("generate"))
    btn_save.config(text=t("save_png"))
    lbl_lang.config(text=t("lang"))
    lang_menu_var.set(LANG[current_lang][current_lang])
    # If preview exists, update the frame title; if not, clear it
    preview_frame.config(text=(t("preview") if qr_img_pil is not None else ""))

# --- UI ---
root = Tk()
root.title(LANG[current_lang]["app_title"])
root.geometry("680x460")
root.resizable(False, False)

# Top bar with language selector
top = Frame(root)
top.pack(fill=X, padx=12, pady=(12, 0))

lbl_lang = Label(top, text=LANG[current_lang]["lang"], font=("Arial", 10))
lbl_lang.pack(side=LEFT)

lang_menu_var = StringVar(value=LANG[current_lang][current_lang])
lang_menu = Menubutton(top, textvariable=lang_menu_var, relief=RAISED)
menu = Menu(lang_menu, tearoff=0)
menu.add_command(label=LANG["en"]["en"], command=lambda: set_language("en"))
menu.add_command(label=LANG["tr"]["tr"], command=lambda: set_language("tr"))
lang_menu.config(menu=menu)
lang_menu.pack(side=LEFT, padx=(8, 0))

# Input area
content = Frame(root)
content.pack(fill=BOTH, expand=True, padx=12, pady=12)

lbl_input = Label(content, text=LANG[current_lang]["enter_text"], font=("Arial", 12))
lbl_input.grid(row=0, column=0, sticky="w")

entry = Entry(content, width=44, font=("Arial", 11))
entry.grid(row=1, column=0, columnspan=2, sticky="we", pady=(4, 10))

btn_generate = Button(content, text=LANG[current_lang]["generate"], command=generate_qr, bg="#333", fg="white")
btn_generate.grid(row=2, column=0, sticky="w")

btn_save = Button(content, text=LANG[current_lang]["save_png"], command=save_png)
btn_save.grid(row=2, column=1, sticky="e")

# Preview frame (use text=, not textvariable=)
preview_frame = LabelFrame(content, labelanchor="n", text="")
preview_frame.grid(row=3, column=0, columnspan=2, pady=12, sticky="we")
preview_label = Label(preview_frame)
preview_label.pack(padx=12, pady=12)

content.grid_columnconfigure(0, weight=1)
content.grid_columnconfigure(1, weight=1)

apply_language()
root.mainloop()
 