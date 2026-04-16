import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk, ImageDraw, ImageFont
from encryption import Encryption
from decryption import Decryption
from steganography import Steganography
from integrity import Integrity
from Crypto.Random import get_random_bytes

class ModernSteganographyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SecureImage")
        self.root.geometry("1200x800")
        self.root.configure(bg='white')
        self.style = ttk.Style()

        # Modern Color Palette
        self.colors = {
            "primary": "#4A90E2",  # Blue
            "secondary": "#7C4DFF",  # Purple
            "background": "#FFFFFF",  # White
            "surface": "#F8F9FA",  # Light gray for cards
            "text": "#2D3436",  # Dark gray for text
            "accent": "#E84158"  # Red for errors (not used here)
        }

        # Configure styles
        self._setup_styles()
        self.create_main_content()

    def _setup_styles(self):
        self.style.theme_use('clam')
        self.style.configure('TFrame', background=self.colors['background'])
        self.style.configure('TLabel', background=self.colors['background'],
                           foreground=self.colors['text'], font=('Segoe UI', 12))
        self.style.configure('Primary.TButton', font=('Segoe UI', 12, 'bold'),
                           background=self.colors['primary'], foreground='white',
                           borderwidth=0, relief='flat')
        self.style.map('Primary.TButton',
                      background=[('active', self.colors['primary']), ('!disabled', self.colors['primary'])])
        self.style.configure('Card.TFrame', background=self.colors['surface'],
                           borderwidth=1, relief='solid', bordercolor='#E0E0E0')

    def clear_frame(self):
        """Destroy all widgets in the root window."""
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_main_content(self):
        """Create the main content of the application."""
        self.clear_frame()  # Clear the frame before creating new content
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill='both', expand=True, pady=20)

        # Main heading with gradient
        self.create_gradient_text("Secure Image Encryption", 600, 100, size=36)
        ttk.Label(main_frame, text="Protect your sensitive information with military-grade encryption",
                  font=('Segoe UI', 14), foreground="#666666").place(x=600, y=150, anchor='center')

        # Encryption/Decryption cards
        self.create_card(main_frame, "🔒", "Encrypt Image",
                         "Hide secret messages within images using AES-256 encryption",
                         "Start Encrypting", 300, self.show_encrypt_page)
        self.create_card(main_frame, "🔓", "Decrypt Image",
                         "Retrieve hidden messages from encrypted images securely",
                         "Start Decrypting", 900, self.show_decrypt_page)

    def create_gradient_text(self, text, x, y, size=32):
        img = Image.new('RGBA', (800, 80))
        draw = ImageDraw.Draw(img)

        try:
            font = ImageFont.truetype("segoeui.ttf", size)
        except IOError:
            font = ImageFont.load_default()

        draw.text((0, 0), text, font=font, fill=(74, 144, 226))

        # Blue to Purple gradient
        for i in range(img.width):
            r = int(74 + (124 * (i / img.width)))
            g = int(144 - (96 * (i / img.width)))
            b = int(226 + (29 * (i / img.width)))
            draw.line((i, 0, i, img.height), fill=(r, g, b, 255))

        gradient_text = ImageTk.PhotoImage(img)
        label = ttk.Label(self.root, image=gradient_text)
        label.image = gradient_text
        label.place(x=x - 400, y=y - 40)

    def create_card(self, parent, icon, title, text, button_text, xpos, command):
        card = ttk.Frame(parent, style='Card.TFrame', width=350, height=250)
        card.place(x=xpos - 175, y=200)

        # Card content
        ttk.Label(card, text=icon, font=('Segoe UI', 32)).pack(pady=10)
        ttk.Label(card, text=title, font=('Segoe UI', 20, 'bold')).pack()
        ttk.Label(card, text=text, font=('Segoe UI', 12), wraplength=300).pack(pady=10, padx=20)
        ttk.Button(card, text=button_text, style='Primary.TButton', command=command).pack(pady=10)

    def load_encrypt_image(self):
        """Open a file dialog to select an image for encryption."""
        self.image_path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )
        if self.image_path:
            self.encrypt_img_label.config(text=self.image_path.split("/")[-1])

    def load_decrypt_image(self):
        """Open a file dialog to select an image for decryption."""
        self.image_path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )
        if self.image_path:
            self.decrypt_img_label.config(text=self.image_path.split("/")[-1])

    def encrypt_data(self):
        """Encrypt the message and embed it in the selected image."""
        try:
            password = self.encrypt_pass_entry.get()
            message = self.encrypt_msg_entry.get("1.0", tk.END).strip()

            if not password or not message:
                messagebox.showerror("Error", "Password and message are required!")
                return

            # Encryption
            enc = Encryption(password)
            encrypted_data = enc.encrypt(message).encode('utf-8')
            salt = enc.salt

            # Integrity
            integrity_key = get_random_bytes(16)
            integrity = Integrity(integrity_key)
            hmac_value = integrity.generate_hmac(encrypted_data)

            # Combine data
            combined_data = salt + integrity_key + encrypted_data + hmac_value.encode('utf-8')

            # Embed in image
            steg = Steganography(self.image_path, password)
            steg.embed_data(combined_data)

            # Save image
            output_path = filedialog.asksaveasfilename(defaultextension=".png")
            if output_path:
                steg.save_image(output_path)
                messagebox.showinfo("Success", "Encryption successful!")
                self.create_main_content()  # Return to the main page after successful encryption

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def decrypt_message(self):
        """Decrypt the message from the selected image."""
        try:
            password = self.decrypt_pass_entry.get()

            if not password:
                messagebox.showerror("Error", "Password is required!")
                return

            # Extract data
            steg = Steganography(self.image_path, password)
            combined_data = steg.extract_data()

            # Parse components
            salt = combined_data[:16]
            integrity_key = combined_data[16:32]
            encrypted_data = combined_data[32:-64]
            hmac_value = combined_data[-64:].decode('utf-8')

            # Verify integrity
            integrity = Integrity(integrity_key)
            if not integrity.verify_hmac(encrypted_data, hmac_value):
                raise ValueError("HMAC verification failed")

            # Decrypt
            dec = Decryption(password, salt)
            decrypted_msg = dec.decrypt(encrypted_data.decode('utf-8'))

            # Display result
            self.decrypt_msg_display.config(state='normal')
            self.decrypt_msg_display.delete("1.0", tk.END)
            self.decrypt_msg_display.insert("1.0", decrypted_msg)
            self.decrypt_msg_display.config(state='disabled')

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def show_encrypt_page(self):
        self.clear_frame()
        self.create_encrypt_page()

    def show_decrypt_page(self):
        self.clear_frame()
        self.create_decrypt_page()

    def create_encrypt_page(self):
        content_frame = ttk.Frame(self.root, style='Card.TFrame')
        content_frame.place(relx=0.5, rely=0.5, anchor='center', width=800, height=500)

        # Header
        ttk.Label(content_frame, text="🔒 Encrypt Image", font=('Segoe UI', 24, 'bold'),
                  foreground=self.colors['secondary']).place(x=400, y=40, anchor='center')

        # Back button
        ttk.Button(content_frame, text="← Back to Main", style='Nav.TButton',
                   command=self.create_main_content).place(x=20, y=20)

        # Form elements
        ttk.Label(content_frame, text="Select Image:", font=('Segoe UI', 12)).place(x=100, y=100)
        self.encrypt_img_label = ttk.Label(content_frame, text="No image selected",
                                           foreground="#666666")
        self.encrypt_img_label.place(x=250, y=100)
        ttk.Button(content_frame, text="Browse", style='Primary.TButton',
                   command=self.load_encrypt_image).place(x=600, y=95)

        ttk.Label(content_frame, text="Enter Password:", font=('Segoe UI', 12)).place(x=100, y=150)
        self.encrypt_pass_entry = ttk.Entry(content_frame, show="•", font=('Segoe UI', 12))
        self.encrypt_pass_entry.place(x=250, y=150, width=300)

        ttk.Label(content_frame, text="Secret Message:", font=('Segoe UI', 12)).place(x=100, y=200)
        self.encrypt_msg_entry = tk.Text(content_frame, height=6, width=40,
                                         font=('Segoe UI', 12), wrap=tk.WORD,
                                         highlightthickness=1, highlightcolor=self.colors['primary'])
        self.encrypt_msg_entry.place(x=250, y=200)

        ttk.Button(content_frame, text="Encrypt & Save", style='Primary.TButton',
                   command=self.encrypt_data).place(x=400, y=350, anchor='center')

    def create_decrypt_page(self):
        content_frame = ttk.Frame(self.root, style='Card.TFrame')
        content_frame.place(relx=0.5, rely=0.5, anchor='center', width=800, height=500)

        # Header
        ttk.Label(content_frame, text="🔓 Decrypt Image", font=('Segoe UI', 24, 'bold'),
                  foreground=self.colors['secondary']).place(x=400, y=40, anchor='center')

        # Back button
        ttk.Button(content_frame, text="← Back to Main", style='Nav.TButton',
                   command=self.create_main_content).place(x=20, y=20)

        # Form elements
        ttk.Label(content_frame, text="Select Image:", font=('Segoe UI', 12)).place(x=100, y=100)
        self.decrypt_img_label = ttk.Label(content_frame, text="No image selected",
                                           foreground="#666666")
        self.decrypt_img_label.place(x=250, y=100)
        ttk.Button(content_frame, text="Browse", style='Primary.TButton',
                   command=self.load_decrypt_image).place(x=600, y=95)

        ttk.Label(content_frame, text="Enter Password:", font=('Segoe UI', 12)).place(x=100, y=150)
        self.decrypt_pass_entry = ttk.Entry(content_frame, show="•", font=('Segoe UI', 12))
        self.decrypt_pass_entry.place(x=250, y=150, width=300)

        ttk.Label(content_frame, text="Decrypted Message:", font=('Segoe UI', 12)).place(x=100, y=200)
        self.decrypt_msg_display = tk.Text(content_frame, height=6, width=40,
                                           font=('Segoe UI', 12), wrap=tk.WORD,
                                           state='disabled', highlightthickness=1,
                                           highlightcolor=self.colors['primary'])
        self.decrypt_msg_display.place(x=250, y=200)

        ttk.Button(content_frame, text="Decrypt", style='Primary.TButton',
                   command=self.decrypt_message).place(x=400, y=350, anchor='center')

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernSteganographyApp(root)
    root.mainloop()