# Transparency Themes

Windows backdrop materials for Zed: **Acrylic**, **Glass**, **Frosted** and **Solid**, each in dark
and light. **Mica** and **Mica Alt** are coming (see below).

![Transparency Frosted Dark](assets/frosted-dark.webp)

## Themes

Every theme is named *Transparency*, then the effect, then *Dark* or *Light*.

| Theme | What you see behind the editor |
|---|---|
| **Acrylic** | A blur of what is behind the window, with a fairly strong tint. |
| **Glass** | The same blur with a light tint: the most see-through. |
| **Frosted** | The same blur with a strong tint: see-through but calm. |
| **Solid** | No effect: a plain Windows 11 background. |

All eight share one palette: Windows 11 colours for the interface, and a syntax palette chosen to
stay readable over a moving background.

### Dark

| Acrylic | Glass |
|---|---|
| ![Transparency Acrylic Dark](assets/acrylic-dark.webp) | ![Transparency Glass Dark](assets/glass-dark.webp) |
| **Frosted** | **Solid** |
| ![Transparency Frosted Dark](assets/frosted-dark.webp) | ![Transparency Solid Dark](assets/solid-dark.webp) |

### Light

| Acrylic | Glass |
|---|---|
| ![Transparency Acrylic Light](assets/acrylic-light.webp) | ![Transparency Glass Light](assets/glass-light.webp) |
| **Frosted** | **Solid** |
| ![Transparency Frosted Light](assets/frosted-light.webp) | ![Transparency Solid Light](assets/solid-light.webp) |

## Install

1. In Zed, open the Extensions page (`zed: extensions`).
2. Search for **Transparency Themes** and click *Install*.
3. Open the theme selector (`theme selector: toggle`, `Ctrl+K Ctrl+T`) and pick a theme.

To follow the Windows light and dark setting, set a pair in your `settings.json`:

```json
{
  "theme": {
    "mode": "system",
    "light": "Transparency Frosted Light",
    "dark": "Transparency Frosted Dark"
  }
}
```

## Good to know

- **Acrylic is an approximation.** Zed themes can ask for a blur, but not for the Acrylic material
  itself, so this one is a blur with a tint close to Acrylic's.
- **Glass is the most see-through.** Over a bright, busy wallpaper, Frosted or Acrylic is easier to
  read.
- **Requirements:** Windows 10 1809 or later for the blurred themes. On macOS and Linux they depend
  on your compositor.

## Mica and Mica Alt

Zed can show the real Windows 11 Mica materials since September 2026, and both themes are ready in
`tools/build.py`. The Zed extension registry checks themes with an older version of its tooling that
does not accept Mica yet, so they will be added in an update once it does.

To try them now, build them locally (without committing the result) and install this folder as a
dev extension:

```sh
python tools/build.py --mica
```

Mica follows your Windows light or dark setting rather than the theme, so pick the Mica theme that
matches it. It also only shows while the window is active.

## Development

The theme file is generated, so all the themes stay in step. Edit the materials and palettes at
the top of `tools/build.py`, then rebuild:

```sh
python tools/build.py
```

To try your changes, run `zed: install dev extension` in Zed and pick this folder. CI runs
`python tools/build.py --check` and fails if `themes/transparency-themes.json` was edited by hand or
not rebuilt.

## License

[MIT](LICENSE)
