"""
LoRA Explained — a friendly animated explainer (Manim Community v0.20.1).

A ~2 minute video that walks through:
    1. What is fine-tuning?
    2. What are weights?
    3. What is LoRA?
    4. How does LoRA work?
    5. LoRA in production

Everything is built from Pango `Text` and shapes only — no LaTeX required.

Render:
    uv run manim -qh lora_explained.py LoRAExplained
"""

from manim import *

# ---------------------------------------------------------------------------
# Palette — a calm, modern look
# ---------------------------------------------------------------------------
BG = "#0E1117"
INK = "#E6EDF3"
MUTED = "#8B949E"
ACCENT = "#58A6FF"   # blue
WARM = "#F0A35E"     # orange
GREEN = "#56D364"
PINK = "#FF7B9C"
FROZEN = "#7AA2F7"
FONT = "Arial"


class LoRAExplained(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.intro()
        self.what_is_finetuning()
        self.what_are_weights()
        self.what_is_lora()
        self.how_lora_works()
        self.lora_in_production()
        self.outro()

    # -- small helpers -----------------------------------------------------

    def clear_scene(self, run_time=0.6):
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def chapter_card(self, number, title, color=ACCENT):
        """Show a numbered chapter title, then shrink it to a corner banner."""
        num = Text(number, font=FONT, weight=BOLD, color=color).scale(2.4)
        ttl = Text(title, font=FONT, weight=BOLD, color=INK).scale(1.0)
        group = VGroup(num, ttl).arrange(DOWN, buff=0.4)

        self.play(GrowFromCenter(num), run_time=0.6)
        self.play(Write(ttl), run_time=0.7)
        self.wait(0.6)

        banner = Text(f"{number}  {title}", font=FONT, weight=BOLD, color=color).scale(0.5)
        banner.to_corner(UL).shift(RIGHT * 0.2 + DOWN * 0.1)
        self.play(ReplacementTransform(group, banner), run_time=0.7)
        return banner

    # -- 0. Intro ----------------------------------------------------------

    def intro(self):
        title = Text("Fine-tuning with LoRA", font=FONT, weight=BOLD, color=INK).scale(1.4)
        subtitle = Text(
            "teaching a giant brain a new trick — without retraining it",
            font=FONT, color=MUTED,
        ).scale(0.55)
        subtitle.next_to(title, DOWN, buff=0.4)

        underline = Line(LEFT, RIGHT, color=ACCENT).set_width(title.width * 0.7)
        underline.next_to(title, DOWN, buff=0.15)

        self.play(Write(title), run_time=1.2)
        self.play(Create(underline), run_time=0.6)
        self.play(FadeIn(subtitle, shift=UP * 0.2), run_time=0.8)
        self.wait(1.2)
        self.play(
            FadeOut(title), FadeOut(subtitle), FadeOut(underline), run_time=0.7
        )

    # -- 1. What is fine-tuning -------------------------------------------

    def what_is_finetuning(self):
        self.chapter_card("1", "What is fine-tuning?", ACCENT)

        # The "already-smart" robot brain
        brain = self.make_brain(color=FROZEN).scale(0.9).shift(LEFT * 3.2)
        brain_label = Text("A model that already\nlearned A LOT",
                           font=FONT, color=MUTED, line_spacing=0.8).scale(0.45)
        brain_label.next_to(brain, DOWN, buff=0.4)

        self.play(Create(brain), run_time=1.2)
        self.play(FadeIn(brain_label), run_time=0.6)
        self.wait(0.4)

        analogy = VGroup(
            Text("It's like a chef who can cook", font=FONT, color=INK).scale(0.6),
            Text("almost anything...", font=FONT, color=INK).scale(0.6),
            Text("Fine-tuning just teaches them", font=FONT, color=WARM, weight=BOLD).scale(0.6),
            Text("YOUR grandma's secret recipe.", font=FONT, color=WARM, weight=BOLD).scale(0.6),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        analogy.shift(RIGHT * 2.6)

        for line in analogy[:2]:
            self.play(FadeIn(line, shift=RIGHT * 0.2), run_time=0.5)
        self.wait(0.2)
        for line in analogy[2:]:
            self.play(FadeIn(line, shift=RIGHT * 0.2), run_time=0.5)

        # A little "new lesson" sparkles into the brain
        recipe = Text("🍪", font=FONT).scale(1.2).move_to(analogy.get_right() + RIGHT * 0.8)
        self.play(FadeIn(recipe, scale=0.5), run_time=0.4)
        self.play(recipe.animate.move_to(brain.get_center()).scale(0.6), run_time=1.0)
        self.play(Flash(brain.get_center(), color=WARM, line_length=0.4, num_lines=16))
        self.play(brain.animate.set_color(WARM), run_time=0.6)
        self.wait(0.8)
        self.clear_scene()

    # -- 2. What are weights ----------------------------------------------

    def what_are_weights(self):
        self.chapter_card("2", "What are weights?", GREEN)

        intro = Text("Inside the brain are millions of tiny knobs.",
                     font=FONT, color=INK).scale(0.6).to_edge(UP, buff=1.4)
        self.play(FadeIn(intro, shift=DOWN * 0.2), run_time=0.7)

        # A wall of "dimmer knobs"
        rows, cols = 6, 12
        knobs = VGroup()
        for r in range(rows):
            for c in range(cols):
                k = Circle(radius=0.16, color=MUTED, stroke_width=2)
                pointer = Line(k.get_center(), k.get_top(), color=INK, stroke_width=3)
                pointer.rotate(np.random.uniform(-PI, PI), about_point=k.get_center())
                knobs.add(VGroup(k, pointer))
        knobs.arrange_in_grid(rows=rows, cols=cols, buff=0.22)
        knobs.scale(0.8).shift(DOWN * 0.5)

        self.play(LaggedStart(*[GrowFromCenter(k) for k in knobs],
                              lag_ratio=0.01, run_time=1.6))

        caption = Text("Each knob = one \"weight\". It controls how strongly\n"
                       "two ideas connect.",
                       font=FONT, color=MUTED, line_spacing=0.8).scale(0.45)
        caption.next_to(knobs, DOWN, buff=0.4)
        self.play(FadeIn(caption), run_time=0.6)
        self.wait(0.4)

        # "Learning = turning the knobs"
        learn = Text("Learning = turning the knobs.", font=FONT,
                     color=GREEN, weight=BOLD).scale(0.6)
        learn.move_to(intro)
        self.play(ReplacementTransform(intro, learn), run_time=0.6)

        # animate a wave of knobs turning
        anims = []
        for k in knobs:
            anims.append(Rotate(k[1], angle=np.random.uniform(PI / 2, 2 * PI),
                                about_point=k[0].get_center()))
        self.play(LaggedStart(*anims, lag_ratio=0.01, run_time=2.0))
        # color them as "tuned"
        self.play(knobs.animate.set_color(GREEN), run_time=0.6)
        self.wait(0.5)

        # the problem: there are BILLIONS
        problem = Text("Real models have BILLIONS of these knobs.",
                       font=FONT, color=PINK, weight=BOLD).scale(0.6)
        problem.move_to(caption)
        self.play(FadeOut(caption), run_time=0.3)
        self.play(Write(problem), run_time=0.8)
        self.play(Indicate(problem, color=PINK, scale_factor=1.1))
        self.wait(0.8)
        self.clear_scene()

    # -- 3. What is LoRA ---------------------------------------------------

    def what_is_lora(self):
        self.chapter_card("3", "What is LoRA?", WARM)

        full = Text("LoRA = Low-Rank Adaptation", font=FONT, weight=BOLD,
                    color=INK).scale(0.85).to_edge(UP, buff=1.4)
        self.play(Write(full), run_time=1.0)
        self.wait(0.3)

        idea = Text("Turning ALL billions of knobs is slow and expensive.",
                    font=FONT, color=MUTED).scale(0.5)
        idea.next_to(full, DOWN, buff=0.5)
        self.play(FadeIn(idea), run_time=0.6)

        # House-painting analogy
        house = self.make_house().scale(0.9).shift(DOWN * 0.5 + LEFT * 3)
        self.play(Create(house), run_time=1.2)

        cross = VGroup(
            Line(UP + LEFT, DOWN + RIGHT, color=PINK, stroke_width=8),
            Line(UP + RIGHT, DOWN + LEFT, color=PINK, stroke_width=8),
        ).scale(0.9).move_to(house)
        no_text = Text("Don't repaint the\nwhole house...", font=FONT, color=PINK,
                       line_spacing=0.8, weight=BOLD).scale(0.5)
        no_text.next_to(house, DOWN, buff=0.4)
        self.play(Create(cross), FadeIn(no_text), run_time=0.8)
        self.wait(0.6)

        # ...just add a small sticky note layer
        sticky = RoundedRectangle(width=1.6, height=1.6, corner_radius=0.1,
                                  color=WARM, fill_opacity=0.9, stroke_color=INK)
        sticky.shift(DOWN * 0.5 + RIGHT * 3)
        sticky_label = Text("LoRA", font=FONT, color=BG, weight=BOLD).scale(0.6).move_to(sticky)
        yes_text = Text("...just stick on a\ntiny new layer.", font=FONT, color=WARM,
                        line_spacing=0.8, weight=BOLD).scale(0.5)
        yes_text.next_to(sticky, DOWN, buff=0.4)

        self.play(FadeIn(sticky, scale=0.6), Write(sticky_label), run_time=0.8)
        self.play(FadeIn(yes_text), run_time=0.5)
        self.play(Wiggle(sticky))
        self.wait(0.5)

        punch = Text("Freeze the big brain. Train a tiny add-on.",
                     font=FONT, color=GREEN, weight=BOLD).scale(0.6)
        punch.to_edge(DOWN, buff=0.6)
        self.play(
            FadeOut(idea),
            Write(punch), run_time=0.9,
        )
        self.wait(0.9)
        self.clear_scene()

    # -- 4. How LoRA works -------------------------------------------------

    def how_lora_works(self):
        self.chapter_card("4", "How does LoRA work?", ACCENT)

        # Big frozen weight grid W
        W = self.make_grid(6, 6, color=FROZEN, fill=0.25).scale(0.7)
        W.shift(LEFT * 4.2 + UP * 0.3)
        W_label = Text("W  (frozen)", font=FONT, color=FROZEN, weight=BOLD).scale(0.5)
        W_label.next_to(W, DOWN, buff=0.3)
        snow = Text("❄", font=FONT, color=FROZEN).scale(0.7).next_to(W, UP, buff=0.2)
        size_lbl = Text("1,000,000 numbers", font=FONT, color=MUTED).scale(0.4)
        size_lbl.next_to(W_label, DOWN, buff=0.15)

        self.play(FadeIn(W, scale=0.8), Write(W_label), FadeIn(snow), run_time=1.0)
        self.play(FadeIn(size_lbl), run_time=0.4)

        plus = Text("+", font=FONT, color=INK, weight=BOLD).scale(1.2)
        plus.next_to(W, RIGHT, buff=0.6)
        self.play(Write(plus), run_time=0.4)

        # The change ΔW is approximated by two skinny grids: B (tall) x A (wide)
        B = self.make_grid(6, 1, color=WARM, fill=0.6).scale(0.7)
        A = self.make_grid(1, 6, color=GREEN, fill=0.6).scale(0.7)
        B.next_to(plus, RIGHT, buff=0.6)
        times = Text("×", font=FONT, color=INK, weight=BOLD).scale(0.9)
        times.next_to(B, RIGHT, buff=0.35)
        A.next_to(times, RIGHT, buff=0.35)

        B_label = Text("B", font=FONT, color=WARM, weight=BOLD).scale(0.6).next_to(B, DOWN, buff=0.3)
        A_label = Text("A", font=FONT, color=GREEN, weight=BOLD).scale(0.6).next_to(A, DOWN, buff=0.3)

        self.play(FadeIn(B, scale=0.8), Write(B_label), run_time=0.6)
        self.play(Write(times), run_time=0.3)
        self.play(FadeIn(A, scale=0.8), Write(A_label), run_time=0.6)

        explain = Text(
            "Instead of editing all 1,000,000 numbers,\n"
            "LoRA learns two skinny grids that multiply\n"
            "to make the same nudge.",
            font=FONT, color=INK, line_spacing=0.9,
        ).scale(0.5).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(explain, shift=UP * 0.2), run_time=0.8)
        self.wait(0.6)

        # Crayon analogy + the saving
        self.play(FadeOut(explain), run_time=0.4)
        crayon = Text(
            "Like drawing a big picture with a few crayon\n"
            "strokes — instead of coloring every pixel.",
            font=FONT, color=WARM, line_spacing=0.9,
        ).scale(0.5).to_edge(DOWN, buff=1.3)
        self.play(FadeIn(crayon), run_time=0.7)

        saving = Text("Only ~16,000 numbers — about 1.5% of the size!",
                      font=FONT, color=GREEN, weight=BOLD).scale(0.55)
        saving.to_edge(DOWN, buff=0.6)
        self.play(Write(saving), run_time=0.9)
        self.play(Circumscribe(saving, color=GREEN))
        self.wait(0.8)
        self.clear_scene()

    # -- 5. LoRA in production --------------------------------------------

    def lora_in_production(self):
        self.chapter_card("5", "LoRA in production", PINK)

        # One console (frozen base model)
        console = RoundedRectangle(width=3.2, height=2.0, corner_radius=0.15,
                                   color=FROZEN, fill_opacity=0.2, stroke_color=FROZEN)
        console.shift(LEFT * 3.2 + UP * 0.2)
        slot = Rectangle(width=1.4, height=0.18, color=INK, fill_opacity=1)
        slot.move_to(console.get_top()).shift(DOWN * 0.05)
        console_lbl = Text("ONE frozen\nbase model", font=FONT, color=FROZEN,
                           line_spacing=0.8, weight=BOLD).scale(0.5).move_to(console)
        snow = Text("❄", font=FONT, color=FROZEN).scale(0.6).next_to(console, DOWN, buff=0.25)

        self.play(Create(console), FadeIn(slot), run_time=0.9)
        self.play(Write(console_lbl), FadeIn(snow), run_time=0.6)

        intro = Text("Keep one big model. Swap tiny LoRA \"cartridges\".",
                     font=FONT, color=INK).scale(0.55).to_edge(UP, buff=1.4)
        self.play(FadeIn(intro), run_time=0.6)

        # A stack of cartridges (adapters)
        names = [("Legal", WARM), ("Coding", GREEN), ("Poetry", PINK)]
        carts = VGroup()
        for label, col in names:
            cart = RoundedRectangle(width=2.0, height=0.8, corner_radius=0.08,
                                    color=col, fill_opacity=0.85, stroke_color=INK)
            txt = Text(label, font=FONT, color=BG, weight=BOLD).scale(0.5).move_to(cart)
            carts.add(VGroup(cart, txt))
        carts.arrange(DOWN, buff=0.35).shift(RIGHT * 3.5 + UP * 0.2)

        self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.3) for c in carts],
                              lag_ratio=0.2, run_time=1.2))

        carts_lbl = Text("Each ≈ a few MB", font=FONT, color=MUTED).scale(0.45)
        carts_lbl.next_to(carts, DOWN, buff=0.3)
        self.play(FadeIn(carts_lbl), run_time=0.5)
        self.wait(0.3)

        # Snap one cartridge into the console
        chosen = carts[1]
        self.play(chosen.animate.scale(0.7).move_to(slot.get_center() + UP * 0.4),
                  run_time=0.8)
        self.play(chosen.animate.move_to(console.get_center() + DOWN * 0.7), run_time=0.6)
        self.play(Flash(console.get_center(), color=GREEN, num_lines=16))
        result = Text("→ instant coding expert!", font=FONT, color=GREEN,
                      weight=BOLD).scale(0.55)
        result.next_to(console, DOWN, buff=0.7)
        self.play(Write(result), run_time=0.7)
        self.wait(0.9)
        self.clear_scene()

    # -- Outro -------------------------------------------------------------

    def outro(self):
        lines = VGroup(
            Text("Fine-tuning", font=FONT, color=ACCENT, weight=BOLD).scale(0.7),
            Text("teaches an old model new tricks.", font=FONT, color=INK).scale(0.55),
            Text("LoRA", font=FONT, color=WARM, weight=BOLD).scale(0.7),
            Text("does it with a tiny, cheap add-on —", font=FONT, color=INK).scale(0.55),
            Text("freeze the giant, train the small.", font=FONT, color=GREEN,
                 weight=BOLD).scale(0.6),
        ).arrange(DOWN, buff=0.3)

        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.2) for l in lines],
                              lag_ratio=0.3, run_time=2.2))
        self.wait(1.0)
        thanks = Text("Thanks for watching!", font=FONT, color=INK, weight=BOLD).scale(0.7)
        self.play(ReplacementTransform(lines, thanks), run_time=0.9)
        self.play(Circumscribe(thanks, color=ACCENT))
        self.wait(1.2)
        self.play(FadeOut(thanks), run_time=0.8)

    # =====================================================================
    # Shape builders
    # =====================================================================

    def make_brain(self, color=ACCENT):
        """A simple stylized 'brain' from a blobby outline + a few nodes."""
        outline = Circle(radius=1.1, color=color, stroke_width=5)
        outline.set_fill(color, opacity=0.08)
        nodes = VGroup()
        pts = [
            [-0.4, 0.4, 0], [0.4, 0.5, 0], [0.6, -0.2, 0],
            [-0.5, -0.3, 0], [0.0, 0.0, 0], [0.1, -0.6, 0],
        ]
        for p in pts:
            nodes.add(Dot(point=p, radius=0.07, color=color))
        edges = VGroup()
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                if np.random.rand() < 0.5:
                    edges.add(Line(pts[i], pts[j], color=color, stroke_width=2,
                                   stroke_opacity=0.6))
        return VGroup(outline, edges, nodes)

    def make_house(self):
        body = Square(side_length=1.6, color=INK, fill_opacity=0.15, stroke_color=INK)
        roof = Polygon([-1.0, 0.8, 0], [1.0, 0.8, 0], [0, 1.7, 0],
                       color=WARM, fill_opacity=0.4, stroke_color=INK)
        door = Rectangle(width=0.4, height=0.6, color=WARM, fill_opacity=0.6)
        door.move_to(body.get_bottom() + UP * 0.3)
        return VGroup(body, roof, door)

    def make_grid(self, rows, cols, color=ACCENT, fill=0.3):
        """A grid of small squares representing a matrix."""
        cells = VGroup()
        for _ in range(rows * cols):
            cells.add(Square(side_length=0.4, color=color,
                             fill_opacity=fill, stroke_width=1.5, stroke_color=color))
        cells.arrange_in_grid(rows=rows, cols=cols, buff=0.05)
        return cells
