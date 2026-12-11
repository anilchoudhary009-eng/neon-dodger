import random
from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.clock import Clock
from kivy.graphics import Color, RoundedRectangle
from kivy.core.window import Window
from kivy.core.audio import SoundLoader

Window.clearcolor = (0.07, 0.07, 0.12, 1)


class NeonDodgerGame(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.game_state = "MENU"
        self.score = 0
        self.high_score = 0
        self.base_speed = 350
        self.spawn_timer = 0

        # Sound Effects Load Karein
        self.score_sound = SoundLoader.load("score.wav")
        self.gameover_sound = SoundLoader.load("gameover.wav")

        # Player properties
        self.player_w = 70
        self.player_h = 70
        self.player_x = Window.width / 2 - self.player_w / 2
        self.player_y = 120

        self.obstacles = []

        # Live Score Label
        self.score_label = Label(
            text="Score: 0",
            font_size="26sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint=(None, None),
            size=(200, 50),
            pos_hint={"center_x": 0.5, "top": 0.96}
        )
        self.add_widget(self.score_label)
        self.score_label.opacity = 0

        # Menu / Game Over Overlay
        self.overlay = BoxLayout(
            orientation="vertical",
            spacing=20,
            padding=30,
            size_hint=(0.85, 0.55),
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )

        self.title_label = Label(
            text="NEON DODGER",
            font_size="40sp",
            bold=True,
            color=(0, 0.9, 1, 1)
        )
        self.info_label = Label(
            text="Finger drag karke red blocks se bacho!",
            font_size="18sp",
            color=(0.85, 0.85, 0.9, 1),
            halign="center"
        )
        self.credit_label = Label(
            text="Developed by Anil Kumar",
            font_size="20sp",
            bold=True,
            color=(1, 0.8, 0.2, 1)
        )
        self.start_btn = Button(
            text="PLAY GAME",
            font_size="24sp",
            bold=True,
            size_hint=(0.8, None),
            height=70,
            pos_hint={"center_x": 0.5},
            background_normal="",
            background_color=(0.15, 0.75, 0.35, 1)
        )
        self.start_btn.bind(on_press=self.start_game)

        self.overlay.add_widget(self.title_label)
        self.overlay.add_widget(self.info_label)
        self.overlay.add_widget(self.credit_label)
        self.overlay.add_widget(self.start_btn)
        self.add_widget(self.overlay)

        Clock.schedule_interval(self.update, 1.0 / 60.0)

    def start_game(self, *args):
        self.game_state = "PLAYING"
        self.score = 0
        self.spawn_timer = 0
        self.obstacles = []
        self.player_x = self.width / 2 - self.player_w / 2

        self.score_label.text = "Score: 0"
        self.score_label.opacity = 1
        self.overlay.opacity = 0
        self.overlay.disabled = True

    def game_over(self):
        if self.gameover_sound:
            self.gameover_sound.play()

        self.game_state = "GAME_OVER"
        if self.score > self.high_score:
            self.high_score = self.score

        self.score_label.opacity = 0
        self.title_label.text = "GAME OVER"
        self.title_label.color = (1, 0.25, 0.3, 1)
        self.info_label.text = f"Score: {self.score}   |   Best: {self.high_score}"
        self.credit_label.text = "Developed by Anil Kumar"
        self.start_btn.text = "PLAY AGAIN"

        self.overlay.opacity = 1
        self.overlay.disabled = False

    def on_touch_move(self, touch):
        if self.game_state == "PLAYING":
            new_x = touch.x - self.player_w / 2
            self.player_x = max(0, min(self.width - self.player_w, new_x))
        return super().on_touch_move(touch)

    def on_touch_down(self, touch):
        if self.game_state == "PLAYING":
            new_x = touch.x - self.player_w / 2
            self.player_x = max(0, min(self.width - self.player_w, new_x))
            return True
        return super().on_touch_down(touch)

    def update(self, dt):
        self.canvas.before.clear()

        if self.game_state != "PLAYING":
            return

        current_speed = self.base_speed + (self.score * 12)

        self.spawn_timer += dt
        spawn_interval = max(0.35, 0.9 - (self.score * 0.015))
        if self.spawn_timer >= spawn_interval:
            self.spawn_timer = 0
            obs_w = random.randint(60, 120)
            obs_h = 50
            obs_x = random.randint(0, max(10, int(self.width - obs_w)))
            self.obstacles.append([obs_x, self.height, obs_w, obs_h])

        remaining_obstacles = []
        for obs in self.obstacles:
            obs[1] -= current_speed * dt

            if (
                self.player_x < obs[0] + obs[2]
                and self.player_x + self.player_w > obs[0]
                and self.player_y < obs[1] + obs[3]
                and self.player_y + self.player_h > obs[1]
            ):
                self.game_over()
                return

            if obs[1] + obs[3] > 0:
                remaining_obstacles.append(obs)
            else:
                self.score += 1
                self.score_label.text = f"Score: {self.score}"
                if self.score_sound:
                    self.score_sound.play()

        self.obstacles = remaining_obstacles

        with self.canvas.before:
            Color(0, 0.9, 1, 1)
            RoundedRectangle(
                pos=(self.player_x, self.player_y),
                size=(self.player_w, self.player_h),
                radius=[15]
            )

            Color(1, 0.2, 0.3, 1)
            for obs in self.obstacles:
                RoundedRectangle(
                    pos=(obs[0], obs[1]),
                    size=(obs[2], obs[3]),
                    radius=[10]
                )


class NeonDodgerApp(App):
    def build(self):
        return NeonDodgerGame()


if __name__ == "__main__":
    NeonDodgerApp().run()