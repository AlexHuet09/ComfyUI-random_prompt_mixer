import re
import random


class RandomPromptMixer:
    """
    ComfyUI custom node:
    - 10 fixed multiline category text boxes
    - optional UI-only label for each category
    - enable/disable toggle for each category
    - per-run random selection, controlled by seed
    - weighting syntax: line::N
    - comment syntax: lines starting with #
    - blank lines ignored
    - outputs:
        * 10 per-category STRING outputs
        * 1 final concatenated STRING
        * 1 debug STRING
    """

    # -----------------------------
    # ComfyUI node metadata
    # -----------------------------
    CATEGORY = "text/prompt"
    FUNCTION = "mix"

    RETURN_TYPES = (
        "STRING", "STRING", "STRING", "STRING", "STRING",
        "STRING", "STRING", "STRING", "STRING", "STRING",
        "STRING",  # final_prompt
        "STRING",  # debug
    )

    RETURN_NAMES = (
        "category_1",
        "category_2",
        "category_3",
        "category_4",
        "category_5",
        "category_6",
        "category_7",
        "category_8",
        "category_9",
        "category_10",
        "final_prompt",
        "debug",
    )

    # Optional: helps search
    SEARCH_ALIASES = [
        "prompt mixer",
        "random prompt",
        "prompt randomizer",
        "category prompt mixer",
        "prompt combiner",
    ]

    @classmethod
    def INPUT_TYPES(cls):
        """
        Classic ComfyUI INPUT_TYPES API.
        Notes:
        - multiline=True for the category text boxes
        - labels are plain STRING widgets, not included in output
        - control_after_generate=True on seed to get the seed behavior dropdown
        """
        return {
            "required": {
                # Global controls
                "seed": (
                    "INT",
                    {
                        "default": 0,
                        "min": 0,
                        "max": 0xFFFFFFFFFFFFFFFF,
                        "control_after_generate": True,
                        "tooltip": "Seed used for deterministic random prompt selection.",
                    },
                ),
                "delimiter": (
                    "STRING",
                    {
                        "default": ", ",
                        "multiline": False,
                        "placeholder": ",  or \\n or any custom text",
                        "tooltip": (
                            "String used to join chosen lines. "
                            "Examples: ', ' or '\\n'. Literal escape sequences like \\n, \\t, \\r are converted."
                        ),
                    },
                ),

                # Category 1
                "category_1_enabled": ("BOOLEAN", {"default": True}),
                "category_1_label": (
                    "STRING",
                    {
                        "default": "Category 1",
                        "multiline": False,
                        "placeholder": "UI label only",
                    },
                ),
                "category_1_text": (
                    "STRING",
                    {
                        "default": "",
                        "multiline": True,
                        "placeholder": "One candidate per line",
                    },
                ),

                # Category 2
                "category_2_enabled": ("BOOLEAN", {"default": True}),
                "category_2_label": (
                    "STRING",
                    {
                        "default": "Category 2",
                        "multiline": False,
                        "placeholder": "UI label only",
                    },
                ),
                "category_2_text": (
                    "STRING",
                    {
                        "default": "",
                        "multiline": True,
                        "placeholder": "One candidate per line",
                    },
                ),

                # Category 3
                "category_3_enabled": ("BOOLEAN", {"default": True}),
                "category_3_label": (
                    "STRING",
                    {
                        "default": "Category 3",
                        "multiline": False,
                        "placeholder": "UI label only",
                    },
                ),
                "category_3_text": (
                    "STRING",
                    {
                        "default": "",
                        "multiline": True,
                        "placeholder": "One candidate per line",
                    },
                ),

                # Category 4
                "category_4_enabled": ("BOOLEAN", {"default": True}),
                "category_4_label": (
                    "STRING",
                    {
                        "default": "Category 4",
                        "multiline": False,
                        "placeholder": "UI label only",
                    },
                ),
                "category_4_text": (
                    "STRING",
                    {
                        "default": "",
                        "multiline": True,
                        "placeholder": "One candidate per line",
                    },
                ),

                # Category 5
                "category_5_enabled": ("BOOLEAN", {"default": True}),
                "category_5_label": (
                    "STRING",
                    {
                        "default": "Category 5",
                        "multiline": False,
                        "placeholder": "UI label only",
                    },
                ),
                "category_5_text": (
                    "STRING",
                    {
                        "default": "",
                        "multiline": True,
                        "placeholder": "One candidate per line",
                    },
                ),

                # Category 6
                "category_6_enabled": ("BOOLEAN", {"default": True}),
                "category_6_label": (
                    "STRING",
                    {
                        "default": "Category 6",
                        "multiline": False,
                        "placeholder": "UI label only",
                    },
                ),
                "category_6_text": (
                    "STRING",
                    {
                        "default": "",
                        "multiline": True,
                        "placeholder": "One candidate per line",
                    },
                ),

                # Category 7
                "category_7_enabled": ("BOOLEAN", {"default": True}),
                "category_7_label": (
                    "STRING",
                    {
                        "default": "Category 7",
                        "multiline": False,
                        "placeholder": "UI label only",
                    },
                ),
                "category_7_text": (
                    "STRING",
                    {
                        "default": "",
                        "multiline": True,
                        "placeholder": "One candidate per line",
                    },
                ),

                # Category 8
                "category_8_enabled": ("BOOLEAN", {"default": True}),
                "category_8_label": (
                    "STRING",
                    {
                        "default": "Category 8",
                        "multiline": False,
                        "placeholder": "UI label only",
                    },
                ),
                "category_8_text": (
                    "STRING",
                    {
                        "default": "",
                        "multiline": True,
                        "placeholder": "One candidate per line",
                    },
                ),

                # Category 9
                "category_9_enabled": ("BOOLEAN", {"default": True}),
                "category_9_label": (
                    "STRING",
                    {
                        "default": "Category 9",
                        "multiline": False,
                        "placeholder": "UI label only",
                    },
                ),
                "category_9_text": (
                    "STRING",
                    {
                        "default": "",
                        "multiline": True,
                        "placeholder": "One candidate per line",
                    },
                ),

                # Category 10
                "category_10_enabled": ("BOOLEAN", {"default": True}),
                "category_10_label": (
                    "STRING",
                    {
                        "default": "Category 10",
                        "multiline": False,
                        "placeholder": "UI label only",
                    },
                ),
                "category_10_text": (
                    "STRING",
                    {
                        "default": "",
                        "multiline": True,
                        "placeholder": "One candidate per line",
                    },
                ),
            }
        }

    @classmethod
    def IS_CHANGED(cls, seed, delimiter, **kwargs):
        """
        Default / recommended behavior:
        - re-execute when seed changes
        - remain cached when seed and all widgets are unchanged

        This plays well with control_after_generate when the frontend updates seed.
        """
        return {
            "seed": seed,
            "delimiter": delimiter,
            # Include the widgets that actually matter for output.
            # kwargs will contain the category_* inputs because Comfy passes
            # named arguments to IS_CHANGED just like the main function.
            **kwargs,
        }

    # ---------------------------------------------------------
    # Helpers
    # ---------------------------------------------------------

    _WEIGHT_RE = re.compile(r"^(.*?)(?:::([1-9]\d*))?$")

    @staticmethod
    def _decode_delimiter(delimiter: str) -> str:
        """
        Convert common escaped sequences to real characters.
        This lets users type:
          \\n   -> newline
          \\t   -> tab
          \\r   -> carriage return
        while still supporting literal typed text and actual newlines.
        """
        if delimiter is None:
            return ""

        return (
            delimiter
            .replace("\\n", "\n")
            .replace("\\t", "\t")
            .replace("\\r", "\r")
        )

    @classmethod
    def _parse_weighted_lines(cls, text: str):
        """
        Parse a multiline category box into a list of (value, weight).

        Rules:
        - blank lines are ignored
        - lines starting with '#' after stripping are ignored
        - 'value::N' means weight N
        - otherwise weight defaults to 1

        Examples:
            red dress
            blue dress::3
            # comment
        """
        if not text:
            return []

        items = []
        for raw_line in text.splitlines():
            line = raw_line.strip()

            # Skip blank lines
            if not line:
                continue

            # Skip comments
            if line.startswith("#"):
                continue

            match = cls._WEIGHT_RE.match(line)
            if not match:
                # Fallback: treat entire line as weight 1
                items.append((line, 1))
                continue

            value = (match.group(1) or "").strip()
            weight_text = match.group(2)

            # If value became empty after stripping, ignore it
            if not value:
                continue

            weight = int(weight_text) if weight_text is not None else 1

            # Guard against weird inputs, though regex already enforces positive int
            if weight < 1:
                weight = 1

            items.append((value, weight))

        return items

    @staticmethod
    def _choose_weighted(rng: random.Random, items):
        """
        Choose one item from [(value, weight), ...] using the local RNG.
        Returns "" if items is empty.
        """
        if not items:
            return ""

        values = [value for value, _weight in items]
        weights = [weight for _value, weight in items]
        return rng.choices(values, weights=weights, k=1)[0]

    # ---------------------------------------------------------
    # Main node function
    # ---------------------------------------------------------
    def mix(
        self,
        seed,
        delimiter,

        category_1_enabled, category_1_label, category_1_text,
        category_2_enabled, category_2_label, category_2_text,
        category_3_enabled, category_3_label, category_3_text,
        category_4_enabled, category_4_label, category_4_text,
        category_5_enabled, category_5_label, category_5_text,
        category_6_enabled, category_6_label, category_6_text,
        category_7_enabled, category_7_label, category_7_text,
        category_8_enabled, category_8_label, category_8_text,
        category_9_enabled, category_9_label, category_9_text,
        category_10_enabled, category_10_label, category_10_text,
    ):
        """
        For each enabled + non-empty category:
        - parse valid lines
        - choose one random line using the seeded RNG

        Outputs:
        - 10 category strings ("" if skipped / empty)
        - final prompt string
        - debug string
        """

        # Use a local RNG for reproducibility and isolation.
        rng = random.Random(int(seed))

        decoded_delimiter = self._decode_delimiter(delimiter)

        categories = [
            (category_1_enabled, category_1_label, category_1_text),
            (category_2_enabled, category_2_label, category_2_text),
            (category_3_enabled, category_3_label, category_3_text),
            (category_4_enabled, category_4_label, category_4_text),
            (category_5_enabled, category_5_label, category_5_text),
            (category_6_enabled, category_6_label, category_6_text),
            (category_7_enabled, category_7_label, category_7_text),
            (category_8_enabled, category_8_label, category_8_text),
            (category_9_enabled, category_9_label, category_9_text),
            (category_10_enabled, category_10_label, category_10_text),
        ]

        chosen_outputs = []
        debug_lines = []

        for idx, (enabled, label, text) in enumerate(categories, start=1):
            # Disabled category -> skipped
            if not enabled:
                chosen_outputs.append("")
                debug_lines.append(f"[{idx}] {label or f'Category {idx}'}: DISABLED")
                continue

            parsed_items = self._parse_weighted_lines(text)

            # Enabled but no valid candidates -> skipped
            if not parsed_items:
                chosen_outputs.append("")
                debug_lines.append(f"[{idx}] {label or f'Category {idx}'}: EMPTY")
                continue

            chosen = self._choose_weighted(rng, parsed_items)
            chosen_outputs.append(chosen)
            debug_lines.append(f"[{idx}] {label or f'Category {idx}'}: {chosen}")

        # Final prompt contains only non-empty chosen values, in category order.
        final_parts = [s for s in chosen_outputs if s]
        final_prompt = decoded_delimiter.join(final_parts)

        debug_output = "\n".join(debug_lines)

        return (
            chosen_outputs[0],
            chosen_outputs[1],
            chosen_outputs[2],
            chosen_outputs[3],
            chosen_outputs[4],
            chosen_outputs[5],
            chosen_outputs[6],
            chosen_outputs[7],
            chosen_outputs[8],
            chosen_outputs[9],
            final_prompt,
            debug_output,
        )


NODE_CLASS_MAPPINGS = {
    "RandomPromptMixer": RandomPromptMixer,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "RandomPromptMixer": "Random Prompt Mixer",
}
