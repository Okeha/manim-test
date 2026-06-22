# YouTube Automation: LoRA Explained

An animated explainer video about **LoRA (Low-Rank Adaptation)** — a technique for efficiently fine-tuning large language models. Built with [Manim Community](https://www.manim.community/), this project creates a 2-minute visual walkthrough covering everything from the basics of fine-tuning to real-world production use cases.

## What is LoRA?

LoRA is a method for adapting large pre-trained models to new tasks without retraining the entire model. Instead of adjusting billions of parameters, LoRA adds a small trainable layer that captures the necessary changes — reducing memory usage and training time by ~98%.

## Contents

This project includes an animated explainer (`lora_explained.py`) that covers:

1. **What is fine-tuning?** — An analogy of a chef learning a new recipe
2. **What are weights?** — The "knobs" inside neural networks that control behavior
3. **What is LoRA?** — The problem it solves (expensive full retraining) and its elegant solution (tiny add-on layers)
4. **How does LoRA work?** — The mathematics demystified: decomposing weight updates into two small matrices
5. **LoRA in production** — Practical benefits: swapping tiny "cartridges" between different specialized models
6. **Outro** — Key takeaways

## Quick Start

### Prerequisites

- Python 3.11 or higher
- [uv](https://docs.astral.sh/uv/) (for dependency management)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd youtube-automation
   ```

2. Install dependencies using uv:
   ```bash
   uv sync
   ```

### Rendering the Animation

To render the full animation in high quality:

```bash
uv run manim -qh lora_explained.py LoRAExplained
```

#### Rendering Options

- **`-qh`** — High quality (1080p). Use `-ql` for low quality (480p, faster) or `-qm` for medium (720p).
- **`-p`** — Preview the output video immediately after rendering
- **`--disable_caching`** — Disables file caching (useful when tweaking animations)
- **`--write_to_movie`** — Saves as MP4 (default behavior)

Example: Preview the animation in medium quality:
```bash
uv run manim -qm -p lora_explained.py LoRAExplained
```

### Output

The rendered video will be saved to:
```
media/videos/lora_explained/1080p60/LoRAExplained.mp4
```

## Project Structure

```
youtube-automation/
├── main.py                 # Entry point (placeholder)
├── lora_explained.py       # Main animation script
├── pyproject.toml          # Project metadata and dependencies
├── uv.lock                 # Locked dependency versions
└── README.md              # This file
```

## Technical Details

### Animation Framework

- **Manim Community v0.20.1** — Generates mathematical visualizations and animations
- **Text rendering** — Uses Pango Text (no LaTeX required for clean, modern typography)
- **Colors** — A carefully chosen palette for visual hierarchy and accessibility

### Color Palette

The animation uses a modern, calm GitHub Dark-inspired color scheme:

- **Background**: `#0E1117` (deep black)
- **Text**: `#E6EDF3` (light gray)
- **Accents**: Blue (`#58A6FF`), Orange (`#F0A35E`), Green (`#56D364`), Pink (`#FF7B9C`)
- **Frozen layers**: `#7AA2F7` (used for the frozen base model)

### Key Scenes & Implementation

Each section of the explainer is implemented as a method in the `LoRAExplained` class:

- `intro()` — Title card and subtitle
- `what_is_finetuning()` — Chef analogy with animated "learning" sparkle
- `what_are_weights()` — Grid of knobs that rotate and recolor to show learning
- `what_is_lora()` — House/sticky-note analogy for "freeze big, train small"
- `how_lora_works()` — Mathematical visualization of weight decomposition (W = B × A)
- `lora_in_production()` — Cartridge system showing swappable adapters
- `outro()` — Key takeaways and thanks

### Animation Techniques

- **Transformation** — Smooth transitions between scenes using `ReplacementTransform`
- **Staggered animations** — `LaggedStart` for cascading effects
- **Emphasis** — `Indicate` and `Circumscribe` for highlighting key concepts
- **Visual metaphors** — Shapes and colors represent abstract ideas (frozen knobs, sticky notes, cartridges)

## Customization

### Editing Animations

To modify the animation:

1. Edit `lora_explained.py` directly
2. Adjust timing with `run_time` parameters (in seconds)
3. Change colors by modifying the palette at the top of the file
4. Add or remove sections by editing the `construct()` method

Example: Change the accent color to red:
```python
ACCENT = "#FF6B6B"  # red instead of blue
```

### Adding New Scenes

1. Create a new method (e.g., `def new_scene(self):`)
2. Add it to the `construct()` method in the order you want it to appear
3. Use helper methods like `chapter_card()` and `clear_scene()` for consistency

## Dependencies

- **manim** ≥0.20.1 — Animation engine
- **Python** ≥3.11 — Runtime requirement

See `pyproject.toml` for the complete dependency list.

## Video Output

The rendered animation is a **1920×1080 @ 60fps** MP4 video, approximately 2 minutes long. It's optimized for YouTube and other streaming platforms.

## License

This project is part of a personal educational series. Feel free to use, modify, and share for non-commercial educational purposes.

## Notes for Content Creators

- The animation is self-contained and doesn't require voiceover (visual storytelling)
- Consider adding narration, background music, or captions for YouTube upload
- The color scheme is colorblind-friendly (tested for common types)
- Frame rate: 60fps (smooth transitions for web viewing)

## Troubleshooting

### Rendering takes too long
Use `-ql` (low quality) for faster iteration while developing:
```bash
uv run manim -ql lora_explained.py LoRAExplained
```

### Animation looks choppy
Ensure your system has adequate disk space (animations cache intermediate frames). Use `--disable_caching` if disk space is limited (trades performance for storage).

### Text rendering issues
Ensure Arial font is available on your system. You can substitute with another sans-serif font by changing `FONT = "Arial"` in the script.

## Future Improvements

- [ ] Add voiceover narration
- [ ] Create variants for different topics (attention, transformers, etc.)
- [ ] Export individual scenes as GIFs for blog posts
- [ ] Add interactive versions with viewer controls

---

**Created with Manim Community** — Mathematical Animation Engine  
For more information, visit [manim.community](https://www.manim.community/)
