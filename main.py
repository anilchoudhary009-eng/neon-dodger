import random
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.clock import Clock
from kivy.graphics import Color, RoundedRectangle, Ellipse
from kivy.core.window import Window
from kivy.core.audio import SoundLoader

Window.clearcolor = (0.07, 0.07, 0.12, 1)

# Global Sound Manager
SOUND_ENABLED = True
SCORE_SOUND = SoundLoader.load("score.wav")
GAMEOVER_SOUND = SoundLoader.load("gameover.wav")


def play_score_sound():
    if SOUND_ENABLED and SCORE_SOUND:
        SCORE_SOUND.play()


def play_gameover_sound():
    if SOUND_ENABLED and GAMEOVER_SOUND:
        GAMEOVER_SOUND.play()


# ==========================================
# 1. MAIN MENU SCREEN
# ==========================================
class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(
            orientation="vertical",
            spacing=18,
            padding=[30, 50, 30, 40]
        )

        title = Label(
            text="NEON GAME HUB",
            font_size="36sp",
            bold=True,
            color=(0, 0.9, 1, 1),
            size_hint=(1, 0.18)
        )

        subtitle = Label(
            text="3-in-1 Arcade & Friends Pack",
            font_size="16sp",
            color=(0.8, 0.8, 0.9, 1),
            size_hint=(1, 0.08)
        )

        btn_dodger = Button(
            text="1. NEON DODGER (1P)",
            font_size="20sp",
            bold=True,
            background_normal="",
            background_color=(0.12, 0.65, 0.85, 1),
            size_hint=(1, 0.14)
        )
        btn_dodger.bind(on_release=lambda x: self.go_to("dodger"))

        btn_breaker = Button(
            text="2. BRICK BREAKER (1P)",
            font_size="20sp",
            bold=True,
            background_normal="",
            background_color=(0.55, 0.25, 0.85, 1),
            size_hint=(1, 0.14)
        )
        btn_breaker.bind(on_release=lambda x: self.go_to("breaker"))

        btn_ttt = Button(
            text="3. TIC-TAC-TOE (2P FRIENDS)",
            font_size="20sp",
            bold=True,
            background_normal="",
            background_color=(0.15, 0.72, 0.4, 1),
            size_hint=(1, 0.14)
        )
        btn_ttt.bind(on_release=lambda x: self.go_to("ttt"))

        self.sound_btn = Button(
            text="SOUND: ON",
            font_size="18sp",
            bold=True,
            background_normal="",
            background_color=(0.25, 0.25, 0.35, 1),
            size_hint=(0.6, 0.11),
            pos_hint={"center_x": 0.5}
        )
        self.sound_btn.bind(on_release=self.toggle_sound)

        credit = Label(
            text="Developed by Anil Kumar",
            font_size="18sp",
            bold=True,
            color=(1, 0.8, 0.2, 1),
            size_hint=(1, 0.1)
        )

        layout.add_widget(title)
        layout.add_widget(subtitle)
        layout.add_widget(btn_dodger)
        layout.add_widget(btn_breaker)
        layout.add_widget(btn_ttt)
        layout.add_widget(self.sound_btn)
        layout.add_widget(credit)
        self.add_widget(layout)

    def go_to(self, screen_name):
        self.manager.current = screen_name

    def toggle_sound(self, *args):
        global SOUND_ENABLED
        SOUND_ENABLED = not SOUND_ENABLED
        self.sound_btn.text = "SOUND: ON" if SOUND_ENABLED else "SOUND: OFF"
        self.sound_btn.background_color = (
            (0.25, 0.25, 0.35, 1) if SOUND_ENABLED else (0.6, 0.2, 0.2, 1)
        )


# ==========================================
# 2. GAME 1: NEON DODGER (1P)
# ==========================================
class DodgerScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.root_layout = FloatLayout()
        self.add_widget(self.root_layout)

        self.game_state = "MENU"
        self.score = 0
        self.high_score = 0
        self.base_speed = 350
        self.spawn_timer = 0
        self.obstacles = []
        self.clock_event = None

        self.player_w = 68
        self.player_h = 68
        self.player_x = Window.width / 2 - self.player_w / 2
        self.player_y = 120

        # Top Bar
        self.back_btn = Button(
            text="< MENU",
            font_size="16sp",
            bold=True,
            size_hint=(None, None),
            size=(110, 46),
            pos_hint={"x": 0.03, "top": 0.97},
            background_normal="",
            background_color=(0.25, 0.25, 0.35, 1)
        )
        self.back_btn.bind(on_release=self.go_back)
        self.root_layout.add_widget(self.back_btn)

        self.score_label = Label(
            text="Score: 0",
            font_size="24sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint=(None, None),
            size=(180, 46),
            pos_hint={"right": 0.97, "top": 0.97}
        )
        self.root_layout.add_widget(self.score_label)

        # Overlay
        self.overlay = BoxLayout(
            orientation="vertical",
            spacing=18,
            padding=25,
            size_hint=(0.85, 0.48),
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )
        self.title_label = Label(
            text="NEON DODGER",
            font_size="34sp",
            bold=True,
            color=(0, 0.9, 1, 1)
        )
        self.info_label = Label(
            text="Finger drag karke red blocks se bacho!",
            font_size="18sp",
            color=(0.85, 0.85, 0.9, 1)
        )
        self.start_btn = Button(
            text="PLAY",
            font_size="22sp",
            bold=True,
            size_hint=(0.75, None),
            height=64,
            pos_hint={"center_x": 0.5},
            background_normal="",
            background_color=(0.15, 0.75, 0.35, 1)
        )
        self.start_btn.bind(on_release=self.start_game)

        self.overlay.add_widget(self.title_label)
        self.overlay.add_widget(self.info_label)
        self.overlay.add_widget(self.start_btn)
        self.root_layout.add_widget(self.overlay)

    def on_enter(self):
        self.game_state = "MENU"
        self.obstacles = []
        self.root_layout.canvas.before.clear()
        self.title_label.text = "NEON DODGER"
        self.title_label.color = (0, 0.9, 1, 1)
        self.info_label.text = f"Best Score: {self.high_score}"
        self.start_btn.text = "PLAY"
        self.overlay.opacity = 1
        self.overlay.disabled = False
        self.score_label.text = "Score: 0"
        self.clock_event = Clock.schedule_interval(self.update, 1.0 / 60.0)

    def on_leave(self):
        if self.clock_event:
            self.clock_event.cancel()
            self.clock_event = None
        self.root_layout.canvas.before.clear()

    def go_back(self, *args):
        self.manager.current = "menu"

    def start_game(self, *args):
        self.game_state = "PLAYING"
        self.score = 0
        self.spawn_timer = 0
        self.obstacles = []
        self.player_x = self.width / 2 - self.player_w / 2
        self.score_label.text = "Score: 0"
        self.overlay.opacity = 0
        self.overlay.disabled = True

    def game_over(self):
        play_gameover_sound()
        self.game_state = "GAME_OVER"
        if self.score > self.high_score:
            self.high_score = self.score
        self.title_label.text = "GAME OVER"
        self.title_label.color = (1, 0.25, 0.3, 1)
        self.info_label.text = f"Score: {self.score}  |  Best: {self.high_score}"
        self.start_btn.text = "PLAY AGAIN"
        self.overlay.opacity = 1
        self.overlay.disabled = False

    def on_touch_down(self, touch):
        if self.back_btn.collide_point(*touch.pos):
            return super().on_touch_down(touch)
        if self.game_state == "PLAYING":
            self.player_x = max(0, min(self.width - self.player_w, touch.x - self.player_w / 2))
            return True
        return super().on_touch_down(touch)

    def on_touch_move(self, touch):
        if self.game_state == "PLAYING":
            self.player_x = max(0, min(self.width - self.player_w, touch.x - self.player_w / 2))
            return True
        return super().on_touch_move(touch)

    def update(self, dt):
        self.root_layout.canvas.before.clear()
        if self.game_state != "PLAYING":
            return

        current_speed = self.base_speed + (self.score * 12)
        self.spawn_timer += dt
        spawn_interval = max(0.35, 0.9 - (self.score * 0.015))
        if self.spawn_timer >= spawn_interval:
            self.spawn_timer = 0
            obs_w = random.randint(60, 115)
            obs_x = random.randint(0, max(10, int(self.width - obs_w)))
            self.obstacles.append([obs_x, self.height, obs_w, 46])

        remaining = []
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
                remaining.append(obs)
            else:
                self.score += 1
                self.score_label.text = f"Score: {self.score}"
                play_score_sound()

        self.obstacles = remaining

        with self.root_layout.canvas.before:
            Color(0, 0.9, 1, 1)
            RoundedRectangle(pos=(self.player_x, self.player_y), size=(self.player_w, self.player_h), radius=[14])
            Color(1, 0.2, 0.3, 1)
            for obs in self.obstacles:
                RoundedRectangle(pos=(obs[0], obs[1]), size=(obs[2], obs[3]), radius=[10])


# ==========================================
# 3. GAME 2: NEON BRICK BREAKER (1P)
# ==========================================
class BrickBreakerScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.root_layout = FloatLayout()
        self.add_widget(self.root_layout)

        self.game_state = "MENU"
        self.score = 0
        self.clock_event = None
        self.bricks = []

        self.paddle_w = 130
        self.paddle_h = 22
        self.paddle_x = 150
        self.paddle_y = 110

        self.ball_r = 14
        self.ball_x = 200
        self.ball_y = 200
        self.ball_vx = 260
        self.ball_vy = 320

        self.back_btn = Button(
            text="< MENU",
            font_size="16sp",
            bold=True,
            size_hint=(None, None),
            size=(110, 46),
            pos_hint={"x": 0.03, "top": 0.97},
            background_normal="",
            background_color=(0.25, 0.25, 0.35, 1)
        )
        self.back_btn.bind(on_release=self.go_back)
        self.root_layout.add_widget(self.back_btn)

        self.score_label = Label(
            text="Score: 0",
            font_size="24sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint=(None, None),
            size=(180, 46),
            pos_hint={"right": 0.97, "top": 0.97}
        )
        self.root_layout.add_widget(self.score_label)

        self.overlay = BoxLayout(
            orientation="vertical",
            spacing=18,
            padding=25,
            size_hint=(0.85, 0.45),
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )
        self.title_label = Label(
            text="BRICK BREAKER",
            font_size="32sp",
            bold=True,
            color=(0.7, 0.4, 1, 1)
        )
        self.info_label = Label(
            text="Paddle drag karke sabhi bricks todo!",
            font_size="18sp",
            color=(0.85, 0.85, 0.9, 1)
        )
        self.start_btn = Button(
            text="PLAY",
            font_size="22sp",
            bold=True,
            size_hint=(0.75, None),
            height=64,
            pos_hint={"center_x": 0.5},
            background_normal="",
            background_color=(0.55, 0.25, 0.85, 1)
        )
        self.start_btn.bind(on_release=self.start_game)

        self.overlay.add_widget(self.title_label)
        self.overlay.add_widget(self.info_label)
        self.overlay.add_widget(self.start_btn)
        self.root_layout.add_widget(self.overlay)

    def on_enter(self):
        self.game_state = "MENU"
        self.root_layout.canvas.before.clear()
        self.title_label.text = "BRICK BREAKER"
        self.info_label.text = "Paddle drag karke sabhi bricks todo!"
        self.start_btn.text = "PLAY"
        self.overlay.opacity = 1
        self.overlay.disabled = False
        self.clock_event = Clock.schedule_interval(self.update, 1.0 / 60.0)

    def on_leave(self):
        if self.clock_event:
            self.clock_event.cancel()
            self.clock_event = None
        self.root_layout.canvas.before.clear()

    def go_back(self, *args):
        self.manager.current = "menu"

    def build_bricks(self):
        self.bricks = []
        cols = 5
        rows = 5
        gap = 8
        margin = 16
        brick_w = (self.width - (margin * 2) - (gap * (cols - 1))) / cols
        brick_h = 34
        start_y = self.height - 130
        colors = [
            (1, 0.25, 0.4, 1),
            (1, 0.6, 0.15, 1),
            (0.95, 0.9, 0.2, 1),
            (0.2, 0.9, 0.45, 1),
            (0, 0.85, 1, 1)
        ]
        for r in range(rows):
            for c in range(cols):
                bx = margin + c * (brick_w + gap)
                by = start_y - r * (brick_h + gap)
                self.bricks.append([bx, by, brick_w, brick_h, colors[r % len(colors)]])

    def start_game(self, *args):
        self.game_state = "PLAYING"
        self.score = 0
        self.score_label.text = "Score: 0"
        self.paddle_x = self.width / 2 - self.paddle_w / 2
        self.ball_x = self.width / 2
        self.ball_y = self.paddle_y + 40
        self.ball_vx = random.choice([-250, 250])
        self.ball_vy = 340
        self.build_bricks()
        self.overlay.opacity = 0
        self.overlay.disabled = True

    def end_game(self, won=False):
        if won:
            play_score_sound()
            self.title_label.text = "YOU WIN!"
            self.title_label.color = (0.2, 0.95, 0.45, 1)
        else:
            play_gameover_sound()
            self.title_label.text = "GAME OVER"
            self.title_label.color = (1, 0.25, 0.3, 1)
        self.game_state = "GAME_OVER"
        self.info_label.text = f"Final Score: {self.score}"
        self.start_btn.text = "PLAY AGAIN"
        self.overlay.opacity = 1
        self.overlay.disabled = False

    def on_touch_down(self, touch):
        if self.back_btn.collide_point(*touch.pos):
            return super().on_touch_down(touch)
        if self.game_state == "PLAYING":
            self.paddle_x = max(0, min(self.width - self.paddle_w, touch.x - self.paddle_w / 2))
            return True
        return super().on_touch_down(touch)

    def on_touch_move(self, touch):
        if self.game_state == "PLAYING":
            self.paddle_x = max(0, min(self.width - self.paddle_w, touch.x - self.paddle_w / 2))
            return True
        return super().on_touch_move(touch)

    def update(self, dt):
        self.root_layout.canvas.before.clear()
        if self.game_state != "PLAYING":
            return

        self.ball_x += self.ball_vx * dt
        self.ball_y += self.ball_vy * dt

        # Wall bounce
        if self.ball_x - self.ball_r <= 0:
            self.ball_x = self.ball_r
            self.ball_vx = abs(self.ball_vx)
        elif self.ball_x + self.ball_r >= self.width:
            self.ball_x = self.width - self.ball_r
            self.ball_vx = -abs(self.ball_vx)

        if self.ball_y + self.ball_r >= self.height - 60:
            self.ball_y = self.height - 60 - self.ball_r
            self.ball_vy = -abs(self.ball_vy)

        # Bottom miss
        if self.ball_y + self.ball_r < 0:
            self.end_game(won=False)
            return

        # Paddle bounce
        if (
            self.ball_vy < 0
            and self.paddle_x <= self.ball_x <= self.paddle_x + self.paddle_w
            and self.paddle_y <= self.ball_y - self.ball_r <= self.paddle_y + self.paddle_h
        ):
            self.ball_vy = abs(self.ball_vy) * 1.02
            hit_pos = (self.ball_x - (self.paddle_x + self.paddle_w / 2)) / (self.paddle_w / 2)
            self.ball_vx = hit_pos * 340

        # Brick collision
        remaining_bricks = []
        hit = False
        for b in self.bricks:
            bx, by, bw, bh, bcol = b
            if (
                not hit
                and bx <= self.ball_x + self.ball_r
                and self.ball_x - self.ball_r <= bx + bw
                and by <= self.ball_y + self.ball_r
                and self.ball_y - self.ball_r <= by + bh
            ):
                hit = True
                self.ball_vy = -self.ball_vy
                self.score += 10
                self.score_label.text = f"Score: {self.score}"
                play_score_sound()
            else:
                remaining_bricks.append(b)
        self.bricks = remaining_bricks

        if not self.bricks:
            self.end_game(won=True)
            return

        # Draw everything
        with self.root_layout.canvas.before:
            # Paddle
            Color(0, 0.9, 1, 1)
            RoundedRectangle(pos=(self.paddle_x, self.paddle_y), size=(self.paddle_w, self.paddle_h), radius=[10])
            # Ball
            Color(1, 1, 1, 1)
            Ellipse(pos=(self.ball_x - self.ball_r, self.ball_y - self.ball_r), size=(self.ball_r * 2, self.ball_r * 2))
            # Bricks
            for bx, by, bw, bh, bcol in self.bricks:
                Color(*bcol)
                RoundedRectangle(pos=(bx, by), size=(bw, bh), radius=[6])


# ==========================================
# 4. GAME 3: 2-PLAYER TIC-TAC-TOE (FRIENDS)
# ==========================================
class TicTacToeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.turn = "X"
        self.board = [""] * 9
        self.game_over_flag = False
        self.score_x = 0
        self.score_o = 0

        main_box = BoxLayout(orientation="vertical", spacing=15, padding=[20, 20, 20, 25])

        # Top Bar
        top_bar = BoxLayout(size_hint=(1, 0.1), spacing=10)
        back_btn = Button(
            text="< MENU",
            font_size="16sp",
            bold=True,
            size_hint=(0.32, 1),
            background_normal="",
            background_color=(0.25, 0.25, 0.35, 1)
        )
        back_btn.bind(on_release=lambda x: setattr(self.manager, "current", "menu"))

        self.score_lbl = Label(
            text="X: 0   |   O: 0",
            font_size="20sp",
            bold=True,
            color=(1, 0.85, 0.2, 1)
        )
        top_bar.add_widget(back_btn)
        top_bar.add_widget(self.score_lbl)

        self.status_lbl = Label(
            text="Player X's Turn",
            font_size="26sp",
            bold=True,
            color=(0, 0.9, 1, 1),
            size_hint=(1, 0.12)
        )

        # 3x3 Grid
        grid = GridLayout(cols=3, spacing=10, size_hint=(1, 0.62))
        self.cells = []
        for i in range(9):
            btn = Button(
                text="",
                font_size="48sp",
                bold=True,
                background_normal="",
                background_color=(0.14, 0.14, 0.22, 1)
            )
            btn.bind(on_release=lambda inst, idx=i: self.make_move(idx))
            self.cells.append(btn)
            grid.add_widget(btn)

        reset_btn = Button(
            text="NEW ROUND",
            font_size="20sp",
            bold=True,
            size_hint=(0.7, 0.12),
            pos_hint={"center_x": 0.5},
            background_normal="",
            background_color=(0.15, 0.72, 0.4, 1)
        )
        reset_btn.bind(on_release=self.reset_board)

        main_box.add_widget(top_bar)
        main_box.add_widget(self.status_lbl)
        main_box.add_widget(grid)
        main_box.add_widget(reset_btn)
        self.add_widget(main_box)

    def make_move(self, idx):
        if self.game_over_flag or self.board[idx] != "":
            return

        self.board[idx] = self.turn
        self.cells[idx].text = self.turn
        self.cells[idx].color = (0, 0.9, 1, 1) if self.turn == "X" else (1, 0.3, 0.45, 1)
        play_score_sound()

        win_combos = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]
        for a, b, c in win_combos:
            if self.board[a] == self.board[b] == self.board[c] != "":
                self.game_over_flag = True
                if self.turn == "X":
                    self.score_x += 1
                else:
                    self.score_o += 1
                self.score_lbl.text = f"X: {self.score_x}   |   O: {self.score_o}"
                self.status_lbl.text = f"Player {self.turn} WINS!"
                self.status_lbl.color = (0.2, 0.95, 0.45, 1)
                for w in (a, b, c):
                    self.cells[w].background_color = (0.18, 0.45, 0.28, 1)
                return

        if "" not in self.board:
            self.game_over_flag = True
            self.status_lbl.text = "IT'S A DRAW!"
            self.status_lbl.color = (1, 0.8, 0.2, 1)
            play_gameover_sound()
            return

        self.turn = "O" if self.turn == "X" else "X"
        self.status_lbl.text = f"Player {self.turn}'s Turn"
        self.status_lbl.color = (0, 0.9, 1, 1) if self.turn == "X" else (1, 0.3, 0.45, 1)

    def reset_board(self, *args):
        self.board = [""] * 9
        self.turn = "X"
        self.game_over_flag = False
        self.status_lbl.text = "Player X's Turn"
        self.status_lbl.color = (0, 0.9, 1, 1)
        for btn in self.cells:
            btn.text = ""
            btn.background_color = (0.14, 0.14, 0.22, 1)


# ==========================================
# APP ENTRY POINT
# ==========================================
class NeonGameHubApp(App):
    def build(self):
        sm = ScreenManager(transition=FadeTransition(duration=0.18))
        sm.add_widget(MenuScreen(name="menu"))
        sm.add_widget(DodgerScreen(name="dodger"))
        sm.add_widget(BrickBreakerScreen(name="breaker"))
        sm.add_widget(TicTacToeScreen(name="ttt"))
        return sm


if __name__ == "__main__":
    NeonGameHubApp().run()
