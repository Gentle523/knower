import tkinter as tk
import webbrowser
import sqlite3
conn = sqlite3.connect('Myweb_sql3')
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS history (url TEXT)")
conn.commit()
def open_url():
    url = url_entry.get()
    if not url.startswith('http'):
        url = 'https://' + url
    webbrowser.open(url)  # Opens in default system browser [7]
    cursor.execute("INSERT INTO history VALUES (?)", (url,))
    conn.commit()
    url_entry.delete(0, tk.END)
root = tk.Tk()
root.title("Knower V1.2.3 Sulphur")
root.geometry("400x150")
url_label = tk.Label(root, text="Enter URL:")
url_label.pack(pady=5)
url_entry = tk.Entry(root, width=40)
url_entry.pack(pady=5)
open_button = tk.Button(root, text="Open in Browser", command=open_url)
open_button.pack(pady=10)
root.mainloop()
