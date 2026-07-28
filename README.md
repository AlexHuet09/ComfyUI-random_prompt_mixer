# Random Prompt Mixer

A ComfyUI custom node that builds a random prompt by picking one line from each of up to 10 categories and joining them together. Great for randomizing outfits, backgrounds, hairstyles, and more.

## How It Works

Type options into the category boxes — **one option per line**. Each run, the node picks one random line from each enabled category and joins them with your chosen delimiter.

## Inputs

- **seed** — Controls randomization (fixed / randomize / increment / decrement).
- **delimiter** — Text used to join the chosen lines. Default: `, `
- **category_N_enabled** — Toggle a category on/off.
- **category_N_label** — A name for the category (for your organization only — NOT included in the output).
- **category_N_text** — Your list of options, one per line.

## Outputs

- **category_1 … category_10** — The line chosen from each category.
- **final_prompt** — All chosen lines joined with the delimiter. This is the main output.
- **debug** — Shows what was picked from each category.

## Writing Your Lists

Press **Enter** to start a new option. Everything on one line = one complete choice.

Example (Outfit):

red silk dress, high heels
blue jeans, white t-shirt, sneakers
elegant evening gown, diamond necklace

javascript


Commas inside a line are fine — they're just part of that option. Blank lines are ignored.

## Weighting (Optional)

Add `::N` to a line to make it get picked more often (N = a whole number).

red dress
blue dress::3
black dress::10

javascript

No `::N` means weight 1.

## Comments (Optional)

Lines starting with `#` are ignored.

Summer outfits

sundress, sandals

javascript


## Delimiter

The text placed between chosen lines. Default `, `. You can also use `\n` (newline), `\t` (tab), or any custom text.

## Seed

- **Fixed** — same result every run.
- **Randomize** — new combination each run.
- **Increment / Decrement** — step through seeds.

## Installation

1. Copy the folder into `ComfyUI/custom_nodes/`.
2. Restart ComfyUI.
3. Search for **Random Prompt Mixer** (under `text/prompt`).

## Tips

- Use labels to stay organized — they won't appear in your prompt.
- Disable a category instead of deleting your list.
- Connect the `debug` output to a text display to see what was chosen.