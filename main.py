import tkinter as tk
from tkinter import messagebox
import random

cabinets = [
    {
        "id": 1,
        "name": "宿舍自助柜",
        "location": "宿舍楼栋",
        "emoji": "🛏️",
        "items": [
            {"name": "创可贴", "stock": 20, "price": 0.20, "feedback": 0, "icon": "🩹"},
            {"name": "一次性雨衣", "stock": 12, "price": 2.09, "feedback": 0, "icon": "🌧️"},
            {"name": "碘伏", "stock": 8, "price": 0.20, "feedback": 0, "icon": "🧴"},
            {"name": "口罩", "stock": 18, "price": 0.53, "feedback": 0, "icon": "😷"},
            {"name": "一次性鞋套", "stock": 10, "price": 0.35, "feedback": 0, "icon": "👟"},
            {"name": "藿香正气水", "stock": 7, "price": 0.66, "feedback": 0, "icon": "💊"},
            {"name": "纱布", "stock": 9, "price": 1.21, "feedback": 0, "icon": "🩹"},
            {"name": "一次性手套", "stock": 14, "price": 0.70, "feedback": 0, "icon": "🧤"},
            {"name": "止血喷雾", "stock": 6, "price": 9.24, "feedback": 0, "icon": "💨"},
        ]
    },
    {
        "id": 2,
        "name": "操场自助柜",
        "location": "田径场旁",
        "emoji": "⚽",
        "items": [
            {"name": "卫生巾", "stock": 15, "price": 1.32, "feedback": 0, "icon": "🩸"},
            {"name": "小包纸巾", "stock": 25, "price": 0.62, "feedback": 0, "icon": "🧻"},
            {"name": "创可贴", "stock": 22, "price": 0.20, "feedback": 0, "icon": "🩹"},
            {"name": "一次性雨衣", "stock": 13, "price": 2.09, "feedback": 0, "icon": "🌧️"},
            {"name": "碘伏", "stock": 8, "price": 0.20, "feedback": 0, "icon": "🧴"},
            {"name": "口罩", "stock": 17, "price": 0.53, "feedback": 0, "icon": "😷"},
            {"name": "一次性鞋套", "stock": 11, "price": 0.35, "feedback": 0, "icon": "👟"},
            {"name": "藿香正气水", "stock": 8, "price": 0.66, "feedback": 0, "icon": "💊"},
            {"name": "纱布", "stock": 10, "price": 1.21, "feedback": 0, "icon": "🩹"},
            {"name": "止血喷雾", "stock": 6, "price": 9.24, "feedback": 0, "icon": "💨"},
            {"name": "发圈", "stock": 12, "price": 0.44, "feedback": 0, "icon": "🎀"},
            {"name": "防护用品", "stock": 7, "price": 7.70, "feedback": 0, "icon": "🛡️"},
            {"name": "葡萄糖", "stock": 9, "price": 2.50, "feedback": 0, "icon": "🧊"},
        ]
    },
    {
        "id": 3,
        "name": "教学楼自助柜",
        "location": "教学楼一楼",
        "emoji": "📚",
        "items": [
            {"name": "卫生巾", "stock": 14, "price": 1.32, "feedback": 0, "icon": "🩸"},
            {"name": "小包纸巾", "stock": 24, "price": 0.62, "feedback": 0, "icon": "🧻"},
            {"name": "创可贴", "stock": 20, "price": 0.20, "feedback": 0, "icon": "🩹"},
            {"name": "一次性雨衣", "stock": 11, "price": 2.09, "feedback": 0, "icon": "🌧️"},
            {"name": "一次性鞋套", "stock": 10, "price": 0.35, "feedback": 0, "icon": "👟"},
            {"name": "中性笔", "stock": 22, "price": 1.06, "feedback": 0, "icon": "🖊️"},
        ]
    },
    {
        "id": 4,
        "name": "食堂自助柜",
        "location": "食堂大厅",
        "emoji": "🍱",
        "items": [
            {"name": "卫生巾", "stock": 16, "price": 1.32, "feedback": 0, "icon": "🩸"},
            {"name": "小包纸巾", "stock": 28, "price": 0.62, "feedback": 0, "icon": "🧻"},
            {"name": "创可贴", "stock": 21, "price": 0.20, "feedback": 0, "icon": "🩹"},
            {"name": "一次性雨衣", "stock": 12, "price": 2.09, "feedback": 0, "icon": "🌧️"},
            {"name": "一次性鞋套", "stock": 11, "price": 0.35, "feedback": 0, "icon": "👟"},
            {"name": "发圈", "stock": 13, "price": 0.44, "feedback": 0, "icon": "🎀"},
            {"name": "一次性手套", "stock": 15, "price": 0.70, "feedback": 0, "icon": "🧤"},
            {"name": "藿香正气水", "stock": 7, "price": 0.66, "feedback": 0, "icon": "💊"},
        ]
    }
]

hero_lines = [
    "校园应急小站，随时在线 🎒",
    "突发情况，也能从容应对 😎",
    "常用应急商品，即买即用 ✨"
]


def get_status(stock):
    if stock <= 0:
        return "缺货"
    elif stock <= 5:
        return "少量"
    else:
        return "充足"


def get_priority(count):
    if count >= 3:
        return "高"
    elif count >= 1:
        return "中"
    return "低"


def get_status_style(status):
    return {
        "缺货": ("#fee2e2", "#dc2626", "😵"),
        "少量": ("#ffedd5", "#f97316", "🤏"),
        "充足": ("#dcfce7", "#16a34a", "✅")
    }[status]


class ScrollableFrame(tk.Frame):
    def __init__(self, parent, bg):
        super().__init__(parent, bg=bg)
        self.canvas = tk.Canvas(self, bg=bg, highlightthickness=0)
        self.scrollbar = tk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.scroll_frame = tk.Frame(self.canvas, bg=bg)

        self.scroll_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        def on_mousewheel(event):
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        self.canvas.bind_all("<MouseWheel>", on_mousewheel)

    def get_inner(self):
        return self.scroll_frame


class CabinetApp:
    def __init__(self, root):
        self.root = root
        self.root.title("校园应急售卖柜")
        self.root.geometry("390x720")
        self.root.configure(bg="#f7f9f8")
        self.container = tk.Frame(root, bg="#f7f9f8")
        self.container.pack(fill="both", expand=True)
        self.current_cab = None
        self.show_home()

    def clear(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_home(self):
        self.clear()
        self.current_cab = None

        hero = tk.Frame(self.container, bg="#dff8f1")
        hero.pack(fill="x", padx=18, pady=14)
        tk.Label(hero, text="🎒  校园应急小站", font=("微软雅黑", 16, "bold"), bg="#dff8f1", fg="#0f766e").pack(anchor="w", padx=10, pady=(10, 4))
        tk.Label(hero, text=random.choice(hero_lines), font=("微软雅黑", 11), bg="#dff8f1", fg="#115e59").pack(anchor="w", padx=10, pady=(0, 10))

        tk.Label(self.container, text="选择地点", font=("微软雅黑", 14, "bold"), bg="#f7f9f8", fg="#1f2937").pack(anchor="w", padx=22, pady=(8, 6))

        scroll_area = ScrollableFrame(self.container, bg="#f7f9f8")
        scroll_area.pack(fill="both", expand=True, padx=18)
        list_frame = scroll_area.get_inner()

        for cab in cabinets:
            card = tk.Frame(list_frame, bg="white")
            card.pack(fill="x", pady=8)

            head = tk.Frame(card, bg="white")
            head.pack(fill="x", padx=10, pady=8)
            tk.Label(head, text=cab["emoji"], font=("微软雅黑", 26), bg="white").pack(side="left")
            tk.Label(head, text=cab["name"], font=("微软雅黑", 13, "bold"), bg="white", fg="#111827").pack(side="left", padx=8)

            tag = tk.Label(head, text="售卖中", font=("微软雅黑", 9), bg="#e0f2fe", fg="#0369a1", padx=6, pady=2)
            tag.pack(side="right")

            tk.Label(card, text=cab["location"], font=("微软雅黑", 10), bg="white", fg="#6b7280").pack(anchor="w", padx=10)

            stats = tk.Frame(card, bg="white")
            stats.pack(anchor="w", padx=10, pady=6)
            for label_text, value, color in [
                ("商品数", len(cab["items"]), "#2f6feb"),
                ("有货", sum(1 for x in cab["items"] if x["stock"] > 0), "#16a34a"),
                ("缺货", sum(1 for x in cab["items"] if x["stock"] <= 0), "#dc2626"),
            ]:
                block = tk.Frame(stats, bg="white")
                block.pack(side="left", padx=10)
                tk.Label(block, text=value, font=("微软雅黑", 14, "bold"), bg="white", fg=color).pack()
                tk.Label(block, text=label_text, font=("微软雅黑", 9), bg="white", fg="#6b7280").pack()

            tk.Button(card, text="查看商品 →", font=("微软雅黑", 10, "bold"), bg="#2f6feb", fg="white", relief="flat", padx=14, pady=8, command=lambda c=cab: self.show_detail(c)).pack(anchor="e", padx=10, pady=(6, 10))

    def show_detail(self, cabinet):
        self.clear()
        self.current_cab = cabinet
        top = tk.Frame(self.container, bg="#dff8f1")
        top.pack(fill="x", padx=18, pady=14)
        head = tk.Frame(top, bg="#dff8f1")
        head.pack(fill="x", padx=10, pady=8)
        tk.Button(head, text="← 返回", font=("微软雅黑", 10), bg="white", fg="#0f766e", relief="flat", padx=10, pady=6, command=self.show_home).pack(side="left")
        tk.Label(head, text="商品清单", font=("微软雅黑", 14, "bold"), bg="#dff8f1", fg="#0f766e").pack(side="left", padx=12)

        tk.Label(top, text=f"{cabinet['emoji']} {cabinet['name']}", font=("微软雅黑", 16, "bold"), bg="#dff8f1", fg="#111827").pack(anchor="w", padx=10)
        tk.Label(top, text=cabinet["location"], font=("微软雅黑", 10), bg="#dff8f1", fg="#6b7280").pack(anchor="w", padx=10, pady=(0, 10))

        scroll_area = ScrollableFrame(self.container, bg="#f7f9f8")
        scroll_area.pack(fill="both", expand=True, padx=18)
        list_frame = scroll_area.get_inner()

        for item in cabinet["items"]:
            status = get_status(item["stock"])
            bg_color, fg_color, icon = get_status_style(status)
            row = tk.Frame(list_frame, bg="white")
            row.pack(fill="x", pady=6)

            left = tk.Frame(row, bg="white")
            left.pack(side="left", fill="y", padx=10, pady=10)
            tk.Label(left, text=item["icon"], font=("微软雅黑", 20), bg="white").pack(side="left")
            info = tk.Frame(left, bg="white")
            info.pack(side="left", padx=10)
            tk.Label(info, text=item["name"], font=("微软雅黑", 12, "bold"), bg="white", fg="#111827").pack(anchor="w")
            tk.Label(info, text=f"单价 ￥{item['price']:.2f}", font=("微软雅黑", 10), bg="white", fg="#6b7280").pack(anchor="w")

            right = tk.Frame(row, bg="white")
            right.pack(side="right", padx=10)
            status_tag = tk.Label(right, text=f"{icon} {status}", font=("微软雅黑", 10, "bold"), bg=bg_color, fg=fg_color, padx=8, pady=4)
            status_tag.pack(side="right")
            tk.Label(right, text=f"剩余 {item['stock']}", font=("微软雅黑", 11, "bold"), bg="white", fg="#111827").pack(side="right", padx=10)

            def buy_func(it=item):
                if it["stock"] <= 0:
                    messagebox.showerror("提示", "商品已缺货！")
                    return
                ok = messagebox.askyesno("确认购买", f"商品：{it['name']}\n价格：￥{it['price']:.2f}\n确认购买？")
                if ok:
                    it["stock"] -= 1
                    messagebox.showinfo("成功", f"{it['name']} 购买成功！")
                    self.show_detail(self.current_cab)

            if item["stock"] > 0:
                tk.Button(row, text="购买", font=("微软雅黑", 10, "bold"), bg="#16a34a", fg="white", relief="flat", padx=10, pady=4, command=buy_func).pack(side="right", padx=6)
            else:
                tk.Button(row, text="缺货", font=("微软雅黑", 10), bg="#9ca3af", fg="white", relief="flat", padx=10, pady=4, state="disabled").pack(side="right", padx=6)

            if item["feedback"] > 0:
                priority = get_priority(item["feedback"])
                tk.Label(row, text=f"📣 已有 {item['feedback']} 条反馈 · 优先级 {priority}", font=("微软雅黑", 9), bg="white", fg="#f59e0b").pack(anchor="w", padx=10, pady=(0, 8))

        bottom_bar = tk.Frame(self.container, bg="white", height=64)
        bottom_bar.pack(side="bottom", fill="x")
        bottom_bar.pack_propagate(False)
        tk.Button(bottom_bar, text="+ 我要反馈缺货", font=("微软雅黑", 11, "bold"), bg="#2f6feb", fg="white", relief="flat", padx=18, pady=10, command=self.show_feedback).pack(side="left", padx=16, pady=10)

    def show_feedback(self):
        self.clear()
        top = tk.Frame(self.container, bg="#dff8f1")
        top.pack(fill="x", padx=18, pady=14)
        tk.Label(top, text="📢 缺货反馈", font=("微软雅黑", 16, "bold"), bg="#dff8f1", fg="#0f766e").pack(anchor="w", padx=10, pady=10)
        tk.Label(top, text="告诉我们你急需什么，我们会尽快补货。", font=("微软雅黑", 10), bg="#dff8f1", fg="#6b7280").pack(anchor="w", padx=10, pady=(0, 10))

        card = tk.Frame(self.container, bg="white")
        card.pack(fill="x", padx=18)
        tk.Label(card, text="商品名称", font=("微软雅黑", 10), bg="white", fg="#6b7280").grid(row=0, column=0, sticky="w", padx=10, pady=(10, 4))
        name_entry = tk.Entry(card, font=("微软雅黑", 11), relief="flat", bg="#f3f4f6")
        name_entry.grid(row=1, column=0, columnspan=2, sticky="we", padx=10, pady=(0, 10), ipady=8)

        tk.Label(card, text="需要数量", font=("微软雅黑", 10), bg="white", fg="#6b7280").grid(row=2, column=0, sticky="w", padx=10, pady=(6, 4))
        count_entry = tk.Entry(card, font=("微软雅黑", 11), relief="flat", bg="#f3f4f6")
        count_entry.grid(row=3, column=0, columnspan=2, sticky="we", padx=10, pady=(0, 10), ipady=8)
        count_entry.insert(0, "1")
        card.grid_columnconfigure(0, weight=1)
        card.grid_columnconfigure(1, weight=1)

        def submit():
            name = name_entry.get().strip()
            count = count_entry.get().strip()
            if not name:
                messagebox.showwarning("提示", "请填写商品名称")
                return
            if not count.isdigit():
                messagebox.showwarning("提示", "数量必须是数字")
                return
            messagebox.showinfo("成功", f"已提交：{name} × {count}\n感谢你的反馈，我们会尽快处理。")
            self.show_home()

        tk.Button(self.container, text="提交反馈", font=("微软雅黑", 11, "bold"), bg="#2f6feb", fg="white", relief="flat", padx=18, pady=10, command=submit).pack(pady=16)
        tk.Button(self.container, text="返回", font=("微软雅黑", 10), bg="white", fg="#374151", relief="flat", padx=14, pady=8, command=self.show_home).pack()


if __name__ == "__main__":
    root = tk.Tk()
    CabinetApp(root)
    root.mainloop()
