# Flour sack animation study

Can a sack of flour test a puddle without getting wet? Its lower-right corner reaches for the water while its weight stays on the left. A narrow gap under the reaching tip catches the instant before contact.

![Four poses drawn one brush stroke at a time, with the newest stroke in blue](art/flour-sack-stroke-replay.gif)

## Try the exercise

Download the repository and open [index.html](index.html) in a browser. Choose **Replay** under a pose, or drag its slider to follow the nib. The file works offline. The [numbered sheet](art/flour-sack-stroke-order.png) shows the same pen lifts side by side.

1. Start at the upper-left cloth tip. Sweep across the sagging top seam and down the right side to the lower-right tip. Lift.
2. Return to the starting point, descend the left flank, and sweep under the belly. Press where the flour loads the floor. Ease back onto the tip as the cloth lifts.
3. For the puddle pose, skim a shallow loop below the hovering tip. Keep a sliver of paper between cloth and water.

![Stroke order for settle, flinch, peek right, and test the puddle](art/flour-sack-stroke-order.png)

## How the drawings developed

The middle pose in the first pencil sheet stood taller than the resting sack. In the revision it drops to roughly two-thirds of the standing height and spreads across the floor. The puddle drawing then gives the reach a target. In the ink study, the gap above the water still reads with the cloth panels left blank.

| First pencil sheet | Revised pencil sheet |
| --- | --- |
| [![First pencil sheet with a tall middle pose](art/pencil-first.png)](art/pencil-first.png) | [![Revised sheet showing the lower flinch and the lifted rear corner](art/pencil-revised.png)](art/pencil-revised.png) |

| Testing the puddle | Four poses in brush ink |
| --- | --- |
| [![A lower cloth corner hovers above the puddle](art/pencil-puddle.png)](art/pencil-puddle.png) | [![Four faceless flour sack poses in black brush ink](art/ink-gestures.png)](art/ink-gestures.png) |

- [Construction, pose critiques, and brush decisions](notes/drawing-study.md)
- [Full generation prompts for all four image passes](notes/generation-prompts.md)
- [Earlier prompt experiments and reusable prompts](notes/prompt-notebook.md)
- [Original experiment notes supplied with the study](notes/original-experiment-notes.txt)

The pencil and ink explorations used image generation and visual review. The numbered sheet and GIF use explicitly drawn paths and pressure values. Both exports use the same stroke samples.

## Rebuild the sheet and GIF

Open the project directory in a terminal and run the following with Python 3 and Pillow.

```sh
python -m pip install Pillow
python tools/brush_sequence.py
```

The renderer writes both files to `art/`. The reference exports use Georgia and Segoe UI on Windows. The renderer can also use the DejaVu Serif and Sans families. The lettering will depend on the fonts installed. The saved pen paths are in [brush-samples.json](tools/brush-samples.json), and the interactive drawing includes the original Bézier curves and pressure profiles in [index.html](index.html).
