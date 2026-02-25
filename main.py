"""Unhidden Blend - Find and unhide hidden .blend files on Windows."""

import tkinter as tk
from tkinter import filedialog, messagebox
from scanner import find_hidden_blend_files
from unhider import unhide_files


class UnhiddenBlendApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Unhidden Blend")
        self.root.geometry("700x500")
        self.root.minsize(500, 400)

        self.check_vars = []  # list of (BooleanVar, filepath)
        self.checkbuttons = []

        self._build_ui()

    def _build_ui(self):
        # --- Folder selection row ---
        folder_frame = tk.Frame(self.root)
        folder_frame.pack(fill=tk.X, padx=10, pady=(10, 5))

        tk.Label(folder_frame, text="Folder:").pack(side=tk.LEFT)

        self.folder_entry = tk.Entry(folder_frame)
        self.folder_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 5))

        tk.Button(folder_frame, text="Browse", command=self._browse_folder).pack(side=tk.LEFT)

        # --- Search button ---
        tk.Button(self.root, text="Search for Hidden .blend Files", command=self._search).pack(pady=5)

        # --- Results area (scrollable) ---
        results_frame = tk.LabelFrame(self.root, text="Hidden .blend Files")
        results_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.canvas = tk.Canvas(results_frame)
        scrollbar = tk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")),
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor=tk.NW)
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Mouse wheel scrolling
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        # --- Action buttons row ---
        action_frame = tk.Frame(self.root)
        action_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(action_frame, text="Select All", command=self._select_all).pack(side=tk.LEFT, padx=(0, 5))
        tk.Button(action_frame, text="Deselect All", command=self._deselect_all).pack(side=tk.LEFT, padx=(0, 5))
        tk.Button(action_frame, text="Unhide Selected", command=self._unhide_selected).pack(side=tk.LEFT, padx=(0, 5))
        tk.Button(action_frame, text="Unhide All", command=self._unhide_all).pack(side=tk.LEFT)

        # --- Status bar ---
        self.status_var = tk.StringVar(value="Select a folder and click Search.")
        tk.Label(self.root, textvariable=self.status_var, anchor=tk.W, relief=tk.SUNKEN).pack(
            fill=tk.X, padx=10, pady=(0, 10)
        )

    def _browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_entry.delete(0, tk.END)
            self.folder_entry.insert(0, folder)

    def _search(self):
        folder = self.folder_entry.get().strip()
        if not folder:
            messagebox.showwarning("No Folder", "Please select a folder first.")
            return

        self.status_var.set("Searching...")
        self.root.update_idletasks()

        self._clear_results()

        hidden_files = find_hidden_blend_files(folder)

        if not hidden_files:
            self.status_var.set("No hidden .blend files found.")
            return

        for filepath in hidden_files:
            var = tk.BooleanVar(value=False)
            cb = tk.Checkbutton(self.scrollable_frame, text=filepath, variable=var, anchor=tk.W)
            cb.pack(fill=tk.X, padx=5, pady=1)
            self.check_vars.append((var, filepath))
            self.checkbuttons.append(cb)

        self.status_var.set(f"Found {len(hidden_files)} hidden .blend file(s).")

    def _clear_results(self):
        for cb in self.checkbuttons:
            cb.destroy()
        self.check_vars.clear()
        self.checkbuttons.clear()

    def _select_all(self):
        for var, _ in self.check_vars:
            var.set(True)

    def _deselect_all(self):
        for var, _ in self.check_vars:
            var.set(False)

    def _unhide_selected(self):
        selected = [filepath for var, filepath in self.check_vars if var.get()]
        if not selected:
            messagebox.showinfo("Nothing Selected", "Please select files to unhide.")
            return
        self._do_unhide(selected)

    def _unhide_all(self):
        all_files = [filepath for _, filepath in self.check_vars]
        if not all_files:
            messagebox.showinfo("No Files", "No hidden .blend files to unhide.")
            return
        self._do_unhide(all_files)

    def _do_unhide(self, filepaths):
        results = unhide_files(filepaths)
        success_count = sum(1 for _, ok in results if ok)
        fail_count = len(results) - success_count

        # Remove successfully unhidden files from the list
        success_paths = {fp for fp, ok in results if ok}
        remaining = [(var, fp) for var, fp in self.check_vars if fp not in success_paths]

        self._clear_results()
        for filepath in [fp for _, fp in remaining]:
            var = tk.BooleanVar(value=False)
            cb = tk.Checkbutton(self.scrollable_frame, text=filepath, variable=var, anchor=tk.W)
            cb.pack(fill=tk.X, padx=5, pady=1)
            self.check_vars.append((var, filepath))
            self.checkbuttons.append(cb)

        msg = f"Successfully unhid {success_count} file(s)."
        if fail_count:
            msg += f" Failed: {fail_count} file(s)."
        if remaining:
            msg += f" Remaining: {len(remaining)} hidden file(s)."
        self.status_var.set(msg)

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


if __name__ == "__main__":
    root = tk.Tk()
    UnhiddenBlendApp(root)
    root.mainloop()
