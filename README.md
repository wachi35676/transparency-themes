# Transparency Themes

Windows backdrop materials for Zed: **Mica**, **Mica Alt**, **Acrylic**, **Glass**, **Frosted** and
**Solid**, each in dark and light.

![Transparency Frosted Dark](assets/frosted-dark.webp)

## Themes

Every theme is named *Transparency*, then the effect, then *Dark* or *Light*.

| Theme | What you see behind the editor |
|---|---|
| **Mica** | Your wallpaper, softly tinted. The Windows 11 default for app windows. |
| **Mica Alt** | A stronger wallpaper tint, as Windows uses for tabbed apps. |
| **Acrylic** | A blur of what is behind the window, with a fairly strong tint. |
| **Glass** | The same blur with a light tint: the most see-through. |
| **Frosted** | The same blur with a strong tint: see-through but calm. |
| **Solid** | No effect: a plain Windows 11 background. |

All twelve share one palette: Windows 11 colours for the interface, and a syntax palette chosen to
stay readable over a moving background.

### Dark

| Mica | Mica Alt |
|---|---|
| ![Transparency Mica Dark](assets/mica-dark.webp) | ![Transparency Mica Alt Dark](assets/mica-alt-dark.webp) |
| **Acrylic** | **Glass** |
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

- **Mica follows your Windows colour setting, not the theme.** Windows picks Mica's dark or light
  shade from *Settings > Personalization > Colors*. Use the Mica theme that matches it (the
  `"mode": "system"` setting above does this for you). Mica Light on a dark Windows sits on dark
  Mica and is hard to read.
- **Mica only shows while the window is active.** Windows draws it as flat grey on a window in the
  background.
- **Acrylic is an approximation.** Zed themes can ask Windows for Mica, Mica Alt or a blur, but not
  for the Acrylic material itself, so this one is a blur with a tint close to Acrylic's.
- **Glass is the most see-through.** Over a bright, busy wallpaper, Frosted or Acrylic is easier to
  read.
- **Requirements:** Windows 11 22H2 or later for Mica and Mica Alt; Windows 10 1809 or later for the
  blurred themes. On macOS and Linux the blurred themes depend on your compositor, and Mica falls
  back to opaque. Mica in themes needs a Zed build from September 2026 or later; older builds show
  those two themes opaque.

## Development

The theme file is generated, so all twelve themes stay in step. Edit the materials and palettes at
the top of `tools/build.py`, then rebuild:

```sh
python tools/build.py
```

To try your changes, run `zed: install dev extension` in Zed and pick this folder. CI runs
`python tools/build.py --check` and fails if `themes/transparency-themes.json` was edited by hand or
not rebuilt.

## License

[MIT](LICENSE)
