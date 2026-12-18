import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class CarpimPaneli(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=24, spacing=16, **kwargs)
        self.a = 0
        self.b = 0
        self.dogru = 0
        self.toplam = 0

        self.skor_label = Label(text="Doğru: 0 / 0", font_size="20sp", size_hint_y=0.2)
        self.soru_label = Label(text="", font_size="36sp", bold=True, size_hint_y=0.3)

        self.cevap_input = TextInput(
            hint_text="Cevabı yazın",
            input_filter="int",
            multiline=False,
            font_size="28sp",
            size_hint_y=0.2,
        )
        self.cevap_input.bind(on_text_validate=self.kontrol_et)

        self.kontrol_btn = Button(text="Kontrol Et", font_size="22sp", size_hint_y=0.2)
        self.kontrol_btn.bind(on_press=self.kontrol_et)

        self.durum_label = Label(text="Hazır", font_size="18sp", size_hint_y=0.1)

        self.add_widget(self.skor_label)
        self.add_widget(self.soru_label)
        self.add_widget(self.cevap_input)
        self.add_widget(self.kontrol_btn)
        self.add_widget(self.durum_label)

        self.yeni_soru()

    def yeni_soru(self):
        self.a = random.randint(2, 9)
        self.b = random.randint(2, 9)
        self.soru_label.text = f"{self.a} × {self.b} = ?"
        self.cevap_input.text = ""

    def kontrol_et(self, _instance):
        metin = self.cevap_input.text.strip()
        if not metin:
            self.durum_label.text = "Bir sayı gir."
            return

        self.toplam += 1
        if int(metin) == self.a * self.b:
            self.dogru += 1
            self.durum_label.text = "Doğru!"
        else:
            self.durum_label.text = f"Yanlış — Doğrusu: {self.a * self.b}"

        self.skor_label.text = f"Doğru: {self.dogru} / {self.toplam}"
        self.yeni_soru()


class CarpimApp(App):
    def build(self):
        self.title = "Çarpım Alıştırması"
        return CarpimPaneli()


if __name__ == "__main__":
    CarpimApp().run()
