import random
import json
import os

from kivy.app import App
from kivy.clock import Clock
from kivy.core.audio import SoundLoader
from kivy.graphics import Color, Rectangle, Ellipse
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


SAVE_FILE = "guess45_save.json"


class Guess45(App):

    def build(self):

        self.score = 0
        self.best_score = 0
        self.lives = 3
        self.round_number = 1

        self.coins = 0
        self.xp = 0
        self.level = 1

        self.combo = 0
        self.free_guess = False

        self.secret = random.randint(1, 100)
        self.time_left = 45

        self.game_running = False
        self.choices_mode = False

        self.sound_enabled = True

        # =========================================
        # SOUNDS
        # =========================================

        self.sounds = {}

        self.load_sounds()

        # =========================================
        # LOAD DATA
        # =========================================

        self.load_data()

        # =========================================
        # ROOT
        # =========================================

        self.root = FloatLayout()

        # =========================================
        # HORROR BACKGROUND
        # =========================================

        with self.root.canvas.before:

            Color(
                0.003,
                0.001,
                0.008,
                1
            )

            self.bg = Rectangle(
                pos=self.root.pos,
                size=self.root.size
            )

            Color(
                0.65,
                0.0,
                0.015,
                0.28
            )

            self.glow1 = Ellipse(
                pos=(-350, 350),
                size=(850, 850)
            )

            Color(
                0.30,
                0.0,
                0.50,
                0.22
            )

            self.glow2 = Ellipse(
                pos=(250, -350),
                size=(850, 850)
            )

            Color(
                0.90,
                0.0,
                0.0,
                0.12
            )

            self.glow3 = Ellipse(
                pos=(50, 250),
                size=(550, 550)
            )

        self.root.bind(
            pos=self.update_background,
            size=self.update_background
        )

        self.show_menu()

        Clock.schedule_interval(
            self.timer_tick,
            1
        )

        Clock.schedule_interval(
            self.background_animation,
            0.05
        )

        return self.root

    # =========================================
    # SOUNDS
    # =========================================

    def load_sounds(self):

        sound_files = {
            "click": "click.wav",
            "correct": "correct.wav",
            "wrong": "wrong.wav",
            "tick": "tick.wav",
            "timeout": "timeout.wav",
            "levelup": "levelup.wav",
            "coin": "coin.wav",
            "gameover": "gameover.wav",
            "music": "horror_music.mp3"
        }

        for name, filename in sound_files.items():

            try:

                sound = SoundLoader.load(filename)

                if sound:
                    self.sounds[name] = sound

            except:
                pass

    def play_sound(self, name):

        if not self.sound_enabled:
            return

        sound = self.sounds.get(name)

        if sound:

            try:
                sound.stop()
                sound.play()
            except:
                pass

    def start_music(self):

        music = self.sounds.get("music")

        if music:

            try:
                music.loop = True
                music.volume = 0.35
                music.play()
            except:
                pass

    def stop_music(self):

        music = self.sounds.get("music")

        if music:

            try:
                music.stop()
            except:
                pass

    # =========================================
    # SAVE
    # =========================================

    def save_data(self):

        data = {
            "best_score": self.best_score,
            "coins": self.coins,
            "xp": self.xp,
            "level": self.level
        }

        try:

            with open(
                SAVE_FILE,
                "w"
            ) as file:

                json.dump(
                    data,
                    file
                )

        except:
            pass

    # =========================================
    # LOAD
    # =========================================

    def load_data(self):

        if not os.path.exists(
            SAVE_FILE
        ):
            return

        try:

            with open(
                SAVE_FILE,
                "r"
            ) as file:

                data = json.load(file)

            self.best_score = data.get(
                "best_score",
                0
            )

            self.coins = data.get(
                "coins",
                0
            )

            self.xp = data.get(
                "xp",
                0
            )

            self.level = data.get(
                "level",
                1
            )

        except:

            self.best_score = 0
            self.coins = 0
            self.xp = 0
            self.level = 1

    # =========================================
    # BACKGROUND
    # =========================================

    def update_background(
        self,
        instance,
        value
    ):

        self.bg.pos = instance.pos
        self.bg.size = instance.size

    # =========================================
    # BACKGROUND ANIMATION
    # =========================================

    def background_animation(
        self,
        dt
    ):

        if not hasattr(
            self,
            "glow1"
        ):
            return

        x, y = self.glow1.pos

        x += 0.25

        if x > -200:
            x = -350

        self.glow1.pos = (
            x,
            y
        )

        if (
            self.game_running
            and self.time_left <= 5
        ):

            size = random.randint(
                500,
                600
            )

            self.glow3.size = (
                size,
                size
            )

        else:

            self.glow3.size = (
                550,
                550
            )

    # =========================================
    # MENU
    # =========================================

    def show_menu(self):

        self.root.clear_widgets()

        menu = FloatLayout()

        title = Label(
            text="GUESS 45",
            font_size=62,
            bold=True,
            color=(
                1,
                0.01,
                0.01,
                1
            ),
            size_hint=(1, None),
            height=90,
            pos_hint={
                "center_x": 0.5,
                "top": 0.85
            }
        )

        menu.add_widget(title)

        subtitle = Label(
            text="THE HORROR NUMBER CHALLENGE",
            font_size=16,
            bold=True,
            color=(
                1,
                0.50,
                0.50,
                1
            ),
            size_hint=(1, None),
            height=40,
            pos_hint={
                "center_x": 0.5,
                "top": 0.74
            }
        )

        menu.add_widget(subtitle)

        stats = Label(
            text=(
                "LEVEL "
                + str(self.level)
                + "    XP "
                + str(self.xp)
                + "\n"
                + "COINS "
                + str(self.coins)
                + "    BEST "
                + str(self.best_score)
            ),
            font_size=17,
            bold=True,
            color=(
                1,
                0.82,
                0.25,
                1
            ),
            size_hint=(1, None),
            height=65,
            pos_hint={
                "center_x": 0.5,
                "top": 0.63
            }
        )

        menu.add_widget(stats)

        start_button = Button(
            text="START GAME",
            font_size=27,
            bold=True,
            color=(
                1,
                1,
                1,
                1
            ),
            background_normal="",
            background_color=(
                0.70,
                0.01,
                0.01,
                1
            ),
            size_hint=(None, None),
            size=(
                320,
                85
            ),
            pos_hint={
                "center_x": 0.5,
                "center_y": 0.40
            }
        )

        menu.add_widget(start_button)

        start_button.bind(
            on_press=self.start_game
        )

        sound_button = Button(
            text=(
                "SOUND: ON"
                if self.sound_enabled
                else "SOUND: OFF"
            ),
            font_size=16,
            bold=True,
            background_normal="",
            background_color=(
                0.15,
                0.03,
                0.03,
                1
            ),
            size_hint=(None, None),
            size=(
                150,
                50
            ),
            pos_hint={
                "center_x": 0.5,
                "center_y": 0.28
            }
        )

        menu.add_widget(sound_button)

        sound_button.bind(
            on_press=self.toggle_sound
        )

        warning = Label(
            text=(
                "GUESS THE NUMBER\n"
                "SURVIVE 45 SECONDS"
            ),
            font_size=14,
            color=(
                0.85,
                0.55,
                0.55,
                1
            ),
            size_hint=(1, None),
            height=55,
            pos_hint={
                "center_x": 0.5,
                "center_y": 0.18
            }
        )

        menu.add_widget(warning)

        self.root.add_widget(menu)

    # =========================================
    # SOUND TOGGLE
    # =========================================

    def toggle_sound(self, instance):

        self.sound_enabled = not self.sound_enabled

        instance.text = (
            "SOUND: ON"
            if self.sound_enabled
            else "SOUND: OFF"
        )

        if self.sound_enabled:

            self.play_sound("click")
            self.start_music()

        else:

            self.stop_music()

    # =========================================
    # START
    # =========================================

    def start_game(
        self,
        instance
    ):

        self.play_sound("click")

        self.score = 0
        self.lives = 3
        self.round_number = 1
        self.combo = 0
        self.free_guess = False

        self.secret = random.randint(
            1,
            100
        )

        self.time_left = 45

        self.game_running = True
        self.choices_mode = False

        self.start_music()

        self.create_game_screen()

    # =========================================
    # GAME SCREEN
    # =========================================

    def create_game_screen(self):

        self.root.clear_widgets()

        game = FloatLayout()

        self.round_label = Label(
            text="ROUND 1",
            font_size=18,
            bold=True,
            color=(
                1,
                0.55,
                0.55,
                1
            ),
            size_hint=(
                0.5,
                None
            ),
            height=40,
            pos_hint={
                "x": 0.02,
                "top": 0.95
            }
        )

        game.add_widget(
            self.round_label
        )

        self.score_label = Label(
            text="SCORE: 0",
            font_size=18,
            bold=True,
            color=(
                1,
                0.82,
                0.25,
                1
            ),
            size_hint=(
                0.5,
                None
            ),
            height=40,
            pos_hint={
                "x": 0.48,
                "top": 0.95
            }
        )

        game.add_widget(
            self.score_label
        )

        self.coins_label = Label(
            text=(
                "COINS: "
                + str(self.coins)
            ),
            font_size=18,
            bold=True,
            color=(
                1,
                0.80,
                0.20,
                1
            ),
            size_hint=(
                1,
                None
            ),
            height=35,
            pos_hint={
                "center_x": 0.5,
                "top": 0.90
            }
        )

        game.add_widget(
            self.coins_label
        )

        self.lives_label = Label(
            text="LIFE  LIFE  LIFE",
            font_size=18,
            bold=True,
            color=(
                1,
                0.03,
                0.03,
                1
            ),
            size_hint=(
                1,
                None
            ),
            height=45,
            pos_hint={
                "center_x": 0.5,
                "top": 0.85
            }
        )

        game.add_widget(
            self.lives_label
        )

        self.combo_label = Label(
            text="COMBO x0",
            font_size=21,
            bold=True,
            color=(
                1,
                0.50,
                0.05,
                1
            ),
            size_hint=(
                1,
                None
            ),
            height=40,
            pos_hint={
                "center_x": 0.5,
                "top": 0.79
            }
        )

        game.add_widget(
            self.combo_label
        )

        self.timer_label = Label(
            text="45",
            font_size=75,
            bold=True,
            color=(
                1,
                0.08,
                0.03,
                1
            ),
            size_hint=(
                1,
                None
            ),
            height=100,
            pos_hint={
                "center_x": 0.5,
                "top": 0.70
            }
        )

        game.add_widget(
            self.timer_label
        )

        self.message_label = Label(
            text="GUESS THE NUMBER!",
            font_size=21,
            bold=True,
            color=(
                1,
                1,
                1,
                1
            ),
            size_hint=(
                1,
                None
            ),
            height=55,
            pos_hint={
                "center_x": 0.5,
                "center_y": 0.53
            }
        )

        game.add_widget(
            self.message_label
        )

        self.input_box = TextInput(
            hint_text="ENTER 1 - 100",
            input_filter="int",
            multiline=False,
            halign="center",
            font_size=25,
            foreground_color=(
                1,
                1,
                1,
                1
            ),
            background_color=(
                0.015,
                0.015,
                0.02,
                1
            ),
            cursor_color=(
                1,
                0.05,
                0.05,
                1
            ),
            size_hint=(
                None,
                None
            ),
            size=(
                340,
                65
            ),
            pos_hint={
                "center_x": 0.5,
                "center_y": 0.42
            }
        )

        game.add_widget(
            self.input_box
        )

        self.guess_button = Button(
            text="GUESS",
            font_size=26,
            bold=True,
            color=(
                1,
                1,
                1,
                1
            ),
            background_normal="",
            background_color=(
                0.62,
                0.015,
                0.015,
                1
            ),
            size_hint=(
                None,
                None
            ),
            size=(
                240,
                70
            ),
            pos_hint={
                "center_x": 0.5,
                "center_y": 0.30
            }
        )

        game.add_widget(
            self.guess_button
        )

        self.guess_button.bind(
            on_press=self.make_guess
        )

        # =========================================
        # POWER UPS
        # =========================================

        self.plus_button = Button(
            text="+5 SEC\n10 COINS",
            font_size=13,
            bold=True,
            background_normal="",
            background_color=(
                0.05,
                0.35,
                0.12,
                1
            ),
            size_hint=(
                None,
                None
            ),
            size=(
                120,
                60
            ),
            pos_hint={
                "center_x": 0.20,
                "center_y": 0.19
            }
        )

        game.add_widget(
            self.plus_button
        )

        self.plus_button.bind(
            on_press=self.plus_time
        )

        self.hint_button = Button(
            text="HINT\n15 COINS",
            font_size=13,
            bold=True,
            background_normal="",
            background_color=(
                0.08,
                0.18,
                0.55,
                1
            ),
            size_hint=(
                None,
                None
            ),
            size=(
                120,
                60
            ),
            pos_hint={
                "center_x": 0.50,
                "center_y": 0.19
            }
        )

        game.add_widget(
            self.hint_button
        )

        self.hint_button.bind(
            on_press=self.use_hint
        )

        self.free_button = Button(
            text="FREE GUESS\n20 COINS",
            font_size=12,
            bold=True,
            background_normal="",
            background_color=(
                0.45,
                0.08,
                0.45,
                1
            ),
            size_hint=(
                None,
                None
            ),
            size=(
                120,
                60
            ),
            pos_hint={
                "center_x": 0.80,
                "center_y": 0.19
            }
        )

        game.add_widget(
            self.free_button
        )

        self.free_button.bind(
            on_press=self.use_free_guess
        )

        # =========================================
        # REWARDED ADS
        # =========================================

        self.ad_coins_button = Button(
            text="WATCH AD\n+10 COINS",
            font_size=12,
            bold=True,
            background_normal="",
            background_color=(
                0.10,
                0.42,
                0.15,
                1
            ),
            size_hint=(
                None,
                None
            ),
            size=(
                135,
                58
            ),
            pos_hint={
                "center_x": 0.23,
                "center_y": 0.08
            }
        )

        game.add_widget(
            self.ad_coins_button
        )

        self.ad_coins_button.bind(
            on_press=self.watch_ad_coins
        )

        self.ad_time_button = Button(
            text="WATCH AD\n+10 SEC",
            font_size=12,
            bold=True,
            background_normal="",
            background_color=(
                0.55,
                0.12,
                0.08,
                1
            ),
            size_hint=(
                None,
                None
            ),
            size=(
                135,
                58
            ),
            pos_hint={
                "center_x": 0.77,
                "center_y": 0.08
            }
        )

        game.add_widget(
            self.ad_time_button
        )

        self.ad_time_button.bind(
            on_press=self.watch_ad_time
        )

        # =========================================
        # MENU
        # =========================================

        menu_button = Button(
            text="MENU",
            font_size=17,
            bold=True,
            color=(
                1,
                0.75,
                0.75,
                1
            ),
            background_normal="",
            background_color=(
                0.12,
                0.005,
                0.005,
                1
            ),
            size_hint=(
                None,
                None
            ),
            size=(
                130,
                45
            ),
            pos_hint={
                "center_x": 0.5,
                "center_y": 0.025
            }
        )

        game.add_widget(
            menu_button
        )

        menu_button.bind(
            on_press=self.back_to_menu
        )

        # =========================================
        # FOUR CHOICES
        # =========================================

        self.choice_buttons = []

        positions = [
            (0.27, 0.30),
            (0.73, 0.30),
            (0.27, 0.20),
            (0.73, 0.20)
        ]

        for i in range(4):

            button = Button(
                text="?",
                font_size=23,
                bold=True,
                color=(
                    1,
                    1,
                    1,
                    1
                ),
                background_normal="",
                background_color=(
                    0.55,
                    0.01,
                    0.01,
                    1
                ),
                size_hint=(
                    None,
                    None
                ),
                size=(
                    145,
                    60
                ),
                pos_hint={
                    "center_x": positions[i][0],
                    "center_y": positions[i][1]
                }
            )

            button.opacity = 0
            button.disabled = True

            button.bind(
                on_press=self.choice_selected
            )

            game.add_widget(button)

            self.choice_buttons.append(button)

        self.root.add_widget(game)

        Clock.schedule_once(
            self.focus_input,
            0.2
        )

    # =========================================
    # FOCUS
    # =========================================

    def focus_input(
        self,
        dt
    ):

        if self.game_running:

            self.input_box.focus = True

    # =========================================
    # TIMER
    # =========================================

    def timer_tick(
        self,
        dt
    ):

        if not self.game_running:
            return

        if self.choices_mode:
            return

        self.time_left -= 1

        self.timer_label.text = str(
            self.time_left
        )

        if self.time_left <= 10:

            self.timer_label.color = (
                1,
                0,
                0,
                1
            )

        if self.time_left <= 5:

            self.message_label.text = "HURRY!!!"

            self.play_sound("tick")

        if self.time_left <= 0:

            self.time_is_up()

    # =========================================
    # GUESS
    # =========================================

    def make_guess(
        self,
        instance
    ):

        if not self.game_running:
            return

        self.play_sound("click")

        if self.input_box.text == "":

            self.message_label.text = (
                "ENTER A NUMBER!"
            )

            self.input_box.focus = True
            return

        number = int(
            self.input_box.text
        )

        if number < 1 or number > 100:

            self.message_label.text = (
                "NUMBER MUST BE 1 - 100!"
            )

            return

        # =====================================
        # WRONG
        # =====================================

        if number != self.secret:

            self.play_sound("wrong")

            if self.free_guess:

                self.free_guess = False

                self.message_label.text = (
                    "FREE GUESS USED!"
                )

            else:

                self.combo = 0

                if number < self.secret:

                    self.message_label.text = (
                        "HIGHER!"
                    )

                else:

                    self.message_label.text = (
                        "LOWER!"
                    )

            self.combo_label.text = (
                "COMBO x"
                + str(self.combo)
            )

        # =====================================
        # CORRECT
        # =====================================

        else:

            self.play_sound("correct")

            self.combo += 1

            points = 10

            self.score += points

            earned_coins = (
                5
                + self.combo
            )

            self.coins += earned_coins

            self.add_xp(
                30
                + self.combo * 5
            )

            # 100 SCORE REWARD

            if (
                self.score >= 100
                and not hasattr(
                    self,
                    "score_reward_given"
                )
            ):

                self.score_reward_given = True

                self.coins += 20

                self.play_sound("coin")

                self.message_label.text = (
                    "100 SCORE!\n"
                    "+20 COINS BONUS!"
                )

            else:

                self.message_label.text = (
                    "CORRECT!\n"
                    "+10 SCORE"
                )

            self.update_score()
            self.update_coins()

            self.combo_label.text = (
                "COMBO x"
                + str(self.combo)
            )

            self.game_running = False

            self.save_data()

            Clock.schedule_once(
                self.next_round,
                1.2
            )

        self.input_box.text = ""

    # =========================================
    # XP
    # =========================================

    def add_xp(
        self,
        amount
    ):

        self.xp += amount

        needed = (
            self.level * 100
        )

        while self.xp >= needed:

            self.xp -= needed

            self.level += 1

            self.coins += 25

            self.play_sound("levelup")

            needed = (
                self.level * 100
            )

        self.save_data()

    # =========================================
    # +5 SEC
    # =========================================

    def plus_time(
        self,
        instance
    ):

        if not self.game_running:
            return

        self.play_sound("click")

        if self.coins < 10:

            self.message_label.text = (
                "NOT ENOUGH COINS!"
            )

            return

        self.coins -= 10

        self.time_left += 5

        self.message_label.text = (
            "+5 SECONDS!"
        )

        self.update_coins()
        self.save_data()

    # =========================================
    # HINT
    # =========================================

    def use_hint(
        self,
        instance
    ):

        if not self.game_running:
            return

        self.play_sound("click")

        if self.coins < 15:

            self.message_label.text = (
                "NOT ENOUGH COINS!"
            )

            return

        self.coins -= 15

        distance = random.choice(
            [5, 8, 10]
        )

        low = max(
            1,
            self.secret - distance
        )

        high = min(
            100,
            self.secret + distance
        )

        self.message_label.text = (
            "HINT: "
            + str(low)
            + " - "
            + str(high)
        )

        self.update_coins()
        self.save_data()

    # =========================================
    # FREE GUESS
    # =========================================

    def use_free_guess(
        self,
        instance
    ):

        if not self.game_running:
            return

        self.play_sound("click")

        if self.free_guess:

            self.message_label.text = (
                "FREE GUESS ALREADY ACTIVE!"
            )

            return

        if self.coins < 20:

            self.message_label.text = (
                "NOT ENOUGH COINS!"
            )

            return

        self.coins -= 20

        self.free_guess = True

        self.message_label.text = (
            "FREE GUESS ACTIVE!"
        )

        self.update_coins()
        self.save_data()

    # =========================================
    # REWARDED AD - COINS
    # =========================================

    def watch_ad_coins(
        self,
        instance
    ):

        self.play_sound("click")

        self.message_label.text = (
            "TEST AD\n"
            "WATCHING..."
        )

        Clock.schedule_once(
            self.reward_ad_coins,
            2
        )

    def reward_ad_coins(
        self,
        dt
    ):

        self.coins += 10

        self.play_sound("coin")

        self.message_label.text = (
            "AD COMPLETE!\n"
            "+10 COINS"
        )

        self.update_coins()
        self.save_data()

    # =========================================
    # REWARDED AD - TIME
    # =========================================

    def watch_ad_time(
        self,
        instance
    ):

        self.play_sound("click")

        self.message_label.text = (
            "TEST AD\n"
            "WATCHING..."
        )

        Clock.schedule_once(
            self.reward_ad_time,
            2
        )

    def reward_ad_time(
        self,
        dt
    ):

        if not self.game_running:

            self.message_label.text = (
                "AD COMPLETE!"
            )

            return

        self.time_left += 10

        self.play_sound("coin")

        self.message_label.text = (
            "AD COMPLETE!\n"
            "+10 SECONDS"
        )

        self.timer_label.text = str(
            self.time_left
        )

    # =========================================
    # TIME UP
    # =========================================

    def time_is_up(self):

        self.game_running = False
        self.choices_mode = True

        self.play_sound("timeout")

        self.input_box.disabled = True
        self.guess_button.disabled = True

        self.message_label.text = (
            "TIME'S UP! CHOOSE!"
        )

        numbers = []

        while len(numbers) < 3:

            n = random.randint(
                1,
                100
            )

            if (
                n != self.secret
                and n not in numbers
            ):

                numbers.append(n)

        numbers.append(
            self.secret
        )

        random.shuffle(
            numbers
        )

        for i in range(4):

            self.choice_buttons[i].text = str(
                numbers[i]
            )

            self.choice_buttons[i].opacity = 1
            self.choice_buttons[i].disabled = False

    # =========================================
    # CHOICE
    # =========================================

    def choice_selected(
        self,
        button
    ):

        if not self.choices_mode:
            return

        self.play_sound("click")

        selected = int(
            button.text
        )

        self.choices_mode = False

        self.hide_choices()

        if selected == self.secret:

            self.play_sound("correct")

            self.score += 10

            self.coins += 2

            self.add_xp(10)

            self.message_label.text = (
                "LUCKY! +10 SCORE"
            )

            self.update_score()
            self.update_coins()

        else:

            self.play_sound("wrong")

            self.lives -= 1

            self.combo = 0

            self.update_lives()

            self.message_label.text = (
                "WRONG! LIFE LOST!"
            )

        self.save_data()

        if self.lives <= 0:

            Clock.schedule_once(
                self.game_over,
                1
            )

        else:

            Clock.schedule_once(
                self.next_round,
                1
            )

    # =========================================
    # NEXT ROUND
    # =========================================

    def next_round(
        self,
        dt
    ):

        self.round_number += 1

        self.secret = random.randint(
            1,
            100
        )

        self.time_left = max(
            15,
            45 - (
                (self.round_number - 1)
                * 2
            )
        )

        self.game_running = True
        self.choices_mode = False

        self.input_box.disabled = False
        self.guess_button.disabled = False

        self.input_box.text = ""

        self.timer_label.text = str(
            self.time_left
        )

        self.timer_label.color = (
            1,
            0.08,
            0.03,
            1
        )

        self.round_label.text = (
            "ROUND "
            + str(self.round_number)
        )

        self.combo_label.text = (
            "COMBO x"
            + str(self.combo)
        )

        self.message_label.text = (
            "NEW ROUND..."
        )

        self.hide_choices()

        Clock.schedule_once(
            self.focus_input,
            0.1
        )

    # =========================================
    # SCORE
    # =========================================

    def update_score(self):

        self.score_label.text = (
            "SCORE: "
            + str(self.score)
        )

        if self.score > self.best_score:

            self.best_score = self.score

        self.save_data()

    # =========================================
    # COINS
    # =========================================

    def update_coins(self):

        self.coins_label.text = (
            "COINS: "
            + str(self.coins)
        )

    # =========================================
    # LIVES
    # =========================================

    def update_lives(self):

        if self.lives == 3:

            self.lives_label.text = (
                "LIFE  LIFE  LIFE"
            )

        elif self.lives == 2:

            self.lives_label.text = (
                "LIFE  LIFE"
            )

        elif self.lives == 1:

            self.lives_label.text = (
                "LIFE"
            )

        else:

            self.lives_label.text = ""

    # =========================================
    # HIDE CHOICES
    # =========================================

    def hide_choices(self):

        for button in self.choice_buttons:

            button.opacity = 0
            button.disabled = True

    # =========================================
    # GAME OVER
    # =========================================

    def game_over(
        self,
        dt
    ):

        self.game_running = False
        self.choices_mode = False

        self.play_sound("gameover")

        self.message_label.text = (
            "GAME OVER\n"
            "SCORE: "
            + str(self.score)
        )

        self.input_box.disabled = True
        self.guess_button.disabled = True

        self.save_data()

        Clock.schedule_once(
            self.back_to_menu,
            2
        )

    # =========================================
    # MENU
    # =========================================

    def back_to_menu(
        self,
        instance=None
    ):

        self.game_running = False
        self.choices_mode = False

        self.stop_music()

        self.save_data()

        self.show_menu()


Guess45().run()
