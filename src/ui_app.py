"""Tkinter app for logging weight, calories and macros."""
import customtkinter as ctk
from tkcalendar import DateEntry
from tkinter import messagebox
from database import get_log_by_date, insert_log, update_log

# theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def parse_optional_float(value):
    value = value.strip().replace(",", ".")
    if not value:
        return None
    return float(value)


def parse_optional_int(value):
    value = value.strip()
    if not value:
        return None
    return int(value)


def submit_data():
    try:
        weight = float(entry_weight.get().replace(",", "."))
        calories = int(entry_calories.get())

        if weight <= 0 or calories <= 0:
            raise ValueError("Weight and calories must be positive.")

        protein = parse_optional_float(entry_protein.get())
        carbs = parse_optional_float(entry_carbs.get())
        fat = parse_optional_float(entry_fat.get())
        steps = parse_optional_int(entry_steps.get())
        training = training_var.get()

        data = {"weight": weight, "ingested_calories": calories}
        if protein is not None:
            data["protein_g"] = protein
        if carbs is not None:
            data["carbs_g"] = carbs
        if fat is not None:
            data["fat_g"] = fat
        if steps is not None:
            data["steps"] = steps
        if training != "none":
            data["training_done"] = training == "yes"

        selected_date = cal.get_date()
        existing = get_log_by_date(selected_date)

        if existing:
            confirm = messagebox.askyesno(
                "Warning",
                f"A log already exists for {selected_date}.\nReplace it?"
            )
            if not confirm:
                return
            update_log(selected_date, data)
            messagebox.showinfo("Updated", "Log updated successfully.")
        else:
            insert_log(selected_date, data)
            messagebox.showinfo("Success", "Log inserted successfully.")

        for entry in (entry_weight, entry_calories, entry_protein,
                      entry_carbs, entry_fat, entry_steps):
            entry.delete(0, ctk.END)
        training_var.set("none")

    except ValueError as e:
        messagebox.showerror("Validation error", str(e))
    except Exception as e:
        messagebox.showerror("Error", str(e))


# — Main window —
root = ctk.CTk()
root.title("Cut/Bulk Tracker")
root.geometry("420x720")
root.resizable(False, False)

# Title
ctk.CTkLabel(
    root,
    text="Cut/Bulk Tracker",
    font=ctk.CTkFont(size=20, weight="bold")
).pack(pady=(20, 5))

ctk.CTkLabel(
    root,
    text="Daily log",
    font=ctk.CTkFont(size=13),
    text_color="gray"
).pack(pady=(0, 15))

# Date
ctk.CTkLabel(root, text="Date", anchor="w").pack(padx=30, fill="x")
cal = DateEntry(root, width=20, background="#1f538d", foreground="white",
                borderwidth=2, font=("Arial", 11))
cal.pack(padx=30, pady=(2, 10), fill="x")

# Required fields
ctk.CTkLabel(root, text="Weight (kg) *", anchor="w").pack(padx=30, fill="x")
entry_weight = ctk.CTkEntry(root, placeholder_text="e.g. 73.5")
entry_weight.pack(padx=30, pady=(2, 10), fill="x")

ctk.CTkLabel(root, text="Calories *", anchor="w").pack(padx=30, fill="x")
entry_calories = ctk.CTkEntry(root, placeholder_text="e.g. 1850")
entry_calories.pack(padx=30, pady=(2, 10), fill="x")

# Divider
ctk.CTkLabel(
    root,
    text="— Macros (optional) —",
    text_color="gray",
    font=ctk.CTkFont(size=12)
).pack(pady=(5, 5))

ctk.CTkLabel(root, text="Protein (g)", anchor="w").pack(padx=30, fill="x")
entry_protein = ctk.CTkEntry(root, placeholder_text="e.g. 150")
entry_protein.pack(padx=30, pady=(2, 8), fill="x")

ctk.CTkLabel(root, text="Carbs (g)", anchor="w").pack(padx=30, fill="x")
entry_carbs = ctk.CTkEntry(root, placeholder_text="e.g. 200")
entry_carbs.pack(padx=30, pady=(2, 8), fill="x")

ctk.CTkLabel(root, text="Fat (g)", anchor="w").pack(padx=30, fill="x")
entry_fat = ctk.CTkEntry(root, placeholder_text="e.g. 70")
entry_fat.pack(padx=30, pady=(2, 8), fill="x")

# Divider
ctk.CTkLabel(
    root,
    text="— Activity (optional) —",
    text_color="gray",
    font=ctk.CTkFont(size=12)
).pack(pady=(5, 5))

# Training radio buttons
training_var = ctk.StringVar(value="none")
training_frame = ctk.CTkFrame(root, fg_color="transparent")
training_frame.pack(padx=30, fill="x")
ctk.CTkLabel(training_frame, text="Training:").pack(side="left", padx=(0, 10))
ctk.CTkRadioButton(training_frame, text="Yes", variable=training_var, value="yes").pack(side="left", padx=5)
ctk.CTkRadioButton(training_frame, text="No", variable=training_var, value="no").pack(side="left", padx=5)
ctk.CTkRadioButton(training_frame, text="N/A", variable=training_var, value="none").pack(side="left", padx=5)

ctk.CTkLabel(root, text="Steps", anchor="w").pack(padx=30, pady=(10, 0), fill="x")
entry_steps = ctk.CTkEntry(root, placeholder_text="e.g. 10000")
entry_steps.pack(padx=30, pady=(2, 15), fill="x")

# Save button
ctk.CTkButton(
    root,
    text="Save",
    command=submit_data,
    height=40,
    font=ctk.CTkFont(size=14, weight="bold")
).pack(padx=30, pady=(0, 20), fill="x")

root.mainloop()