
import qrcode
from tkinter import Tk, Label, Entry, Button, messagebox
from tkinter.filedialog import asksaveasfilename
from PIL import ImageTk


window = Tk()
window.title("QRCode Generator")
window.geometry("500x500")

window.grid_columnconfigure(1, weight=1)

url_label = Label(window, text="URL")
url_label.grid(row=0, column=0, pady=10, padx=10, sticky="e")

url_entry = Entry(window)
url_entry.grid(row=0, column=1, pady=10, padx=(0, 10), sticky="ew")


qr_image = None
generated_image = None


def generator_button_clicked():
    global qr_image, generated_image

    try:
        url = url_entry.get()

        if url == "":
            messagebox.showwarning("Warning", "Please enter a URL.")
            return

        generated_image = qrcode.make(url)

        generated_image = generated_image.resize((150, 150))

        qr_image = ImageTk.PhotoImage(generated_image)

        image_label.config(image=qr_image)

    except Exception as exception:
        messagebox.showerror("Failed", str(exception))


def save_button_clicked():
    if generated_image is None:
        messagebox.showwarning("Warning", "Generate a QR Code first.")
        return

    file_path = asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")],
        title="Save QR Code"
    )

    if file_path:
        generated_image.save(file_path)
        messagebox.showinfo("Done", "QRCode Saved Successfully.")


generator_button = Button(
    window,
    text="Generate",
    command=generator_button_clicked
)
generator_button.grid(row=0, column=2, pady=10, padx=(0, 10), sticky="w")


image_label = Label(window)
image_label.grid(row=1, column=0, columnspan=3, pady=20)

save_button = Button(
    window,
    text="Save",
    command=save_button_clicked
)
save_button.grid(row=2, column=0, columnspan=3, pady=10)

window.mainloop()
