import os
import sys
import tkinter as tk
from ctypes import byref, c_int, sizeof

if sys.platform == "win32":
    # windll only exists on Windows; importing it on Linux/macOS raises
    # ImportError and kills the app before the UI ever appears.
    from ctypes import windll

# Initialize Tkinter
root = tk.Tk()
root.title("Vigenere Cipher")
# Resolve the icon relative to this script, not the working directory, and
# fall back to the PNG on platforms where Tk cannot use a .ico file.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
try:
    root.iconbitmap(os.path.join(BASE_DIR, "cipher.ico"))
except tk.TclError:
    try:
        _icon_image = tk.PhotoImage(file=os.path.join(BASE_DIR, "cipher.png"))
        root.iconphoto(True, _icon_image)
    except tk.TclError:
        pass  # No usable icon on this platform; run without one.
root.configure(bg='black')

if sys.platform == "win32":
    # DWM window attributes (dark title bar / border colours) are
    # Windows-only; skip them on Linux/macOS.
    HWND = windll.user32.GetParent(root.winfo_id())
    windll.dwmapi.DwmSetWindowAttribute(HWND, 35, byref(c_int(0x00800080)), sizeof(c_int))
    windll.dwmapi.DwmSetWindowAttribute(HWND, 36, byref(c_int(0x00FFFFFF)), sizeof(c_int))
    windll.dwmapi.DwmSetWindowAttribute(HWND, 34, byref(c_int(0x00FF00FF)), sizeof(c_int))

class CipherApp:
    def __init__(self, master):
        self.master = master

        # output
        self.text_output = tk.Text(master, wrap=tk.WORD, width=50, height=10)
        self.text_output.configure(
            bg='black',
            fg='white',
            insertbackground='#F0F',
            highlightbackground="#F0F",
            highlightcolor="#F0F",
            highlightthickness=1,
            bd=0,
            state=tk.DISABLED,  # Set the state to DISABLED to prevent direct editing
        )
        self.text_output.pack(padx=10, pady=10)

        # text entry
        self.text_entry_label = tk.Label(master, text="Enter the text:")
        self.text_entry_label.configure(bg='black', fg='white')
        self.text_entry_label.pack()

        self.text_entry = tk.Entry(master)
        self.text_entry.configure(
            bg='black',
            fg='white',
            insertbackground='#F0F',
            highlightbackground = "#F0F",
            highlightcolor= "#F0F",
            highlightthickness=1,
            relief="solid",
        )
        self.text_entry.pack()

        # spacing1
        self.spacing1 = tk.Frame(bg='black')
        self.spacing1.pack(pady=5)

        # key entry
        self.key_entry_label = tk.Label(master, text="Enter the key:")
        self.key_entry_label.configure(bg='black', fg='white')
        self.key_entry_label.pack()

        self.key_entry = tk.Entry(master)
        self.key_entry.configure(
            bg='black',
            fg='white',
            insertbackground='#F0F',
            highlightbackground = "#F0F",
            highlightcolor= "#F0F",
            highlightthickness=1,
            relief="solid",
        )
        self.key_entry.pack()


        # buttons
        center_frame = tk.Frame(master)
        center_frame.configure(bg='black')
        center_frame.pack(pady=20)

        # encode button
        encode_button_frame = tk.Frame(center_frame)
        encode_button_frame.configure(bg='#F0F')
        encode_button_frame.pack(side=tk.LEFT, padx=5)

        self.encode_button = tk.Button(encode_button_frame, text="Encode", command=self.encode_text)
        self.encode_button.configure(
            bg='#800080',
            fg='white',
            activebackground='black',
            activeforeground='white',
            highlightbackground = "#F0F",
            highlightcolor= "#F0F",
            highlightthickness=1,
            bd=0,
        )
        self.encode_button.pack(padx=1, pady=1)

        # decode button
        decode_button_frame = tk.Frame(center_frame)
        decode_button_frame.configure(bg='#F0F')
        decode_button_frame.pack(side=tk.RIGHT, padx=5)

        self.decode_button = tk.Button(decode_button_frame, text="Decode", command=self.decode_text)
        self.decode_button.configure(
            bg='#800080',
            fg='white',
            activebackground='black',
            activeforeground='white',
            highlightbackground = "#F0F",
            highlightcolor= "#F0F",
            highlightthickness=1,
            bd=0,
        )
        self.decode_button.pack(padx=1, pady=1)

    def encode_text(self):
        self.process_input('E')

    def decode_text(self):
        self.process_input('D')

    def process_input(self, choice):
        string = self.text_entry.get().upper()
        keyword = self.key_entry.get().upper()

        key = generateKey(string, keyword)

        if choice == 'E':
            cipher_text = cipherText(string, key)
            self.add_line(f"Encoded: {cipher_text}")
        elif choice == 'D':
            original_text = originalText(string, key)
            self.add_line(f"Decoded: {original_text}")

    def add_line(self, line):
        # Add a line to the text output and remove the oldest line if there are more than 5 lines
        current_content = self.text_output.get("1.0", tk.END)
        lines = current_content.split("\n")[:-1]  # Remove the last empty line
        if len(lines) >= 2:
            # Remove the oldest line
            self.text_output.config(state=tk.NORMAL)  # Enable editing temporarily
            self.text_output.delete("1.0", f"{len(lines[0]) + 1}.{len(lines[1])}")
            self.text_output.config(state=tk.DISABLED)  # Disable editing again
        # Add the new line
        self.text_output.config(state=tk.NORMAL)  # Enable editing temporarily
        self.text_output.insert(tk.END, f"{line}\n")
        self.text_output.config(state=tk.DISABLED)  # Disable editing again

def generateKey(string, key):
    key = list(key)
    if len(string) == len(key):
        return key
    else:
        for i in range(len(string) - len(key)):
            key.append(key[i % len(key)])
    return "".join(key)

def cipherText(string, key):
    cipher_text = []
    for i in range(len(string)):
        x = (ord(string[i]) + ord(key[i])) % 26
        x += ord('A')
        cipher_text.append(chr(x))
    return "".join(cipher_text)

def originalText(cipher_text, key):
    orig_text = []
    for i in range(len(cipher_text)):
        x = (ord(cipher_text[i]) - ord(key[i]) + 26) % 26
        x += ord('A')
        orig_text.append(chr(x))
    return "".join(orig_text)

if __name__ == "__main__":
    app = CipherApp(root)
    root.mainloop()
