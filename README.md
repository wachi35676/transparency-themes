# Transparency Themes

Windows backdrop materials for Zed, each in dark and light:

| Theme | What you see behind the editor |
|---|---|
| **Mica** | Your wallpaper, softly tinted. The Windows 11 default for app windows. |
| **Mica Alt** | A stronger wallpaper tint, as Windows uses for tabbed apps. |
| **Acrylic** | A blur of the windows behind, with a fairly strong tint. |
| **Glass** | The same blur with a light tint: the most see-through. |
| **Frosted** | The same blur with a strong tint: see-through but calm. |
| **Solid** | No effect: a plain Windows 11 background. |

All twelve share one palette: Windows 11 colours for the interface and a syntax palette made to
stay readable on a moving background.

## Install

Open the Extensions page in Zed, search for **Transparency Themes** and install it. Then open the
theme selector (`theme selector: toggle`) and pick one, for example *Transparency Frosted Dark*.
Every theme is named *Transparency*, then the effect, then *Dark* or *Light*.

## Good to know

- **Windows 11 22H2 or later** for Mica and Mica Alt. Glass, Frosted and Acrylic need Windows 10
  1809 or later. On macOS and Linux the blurred themes depend on your compositor.
- **Mica follows your Windows colour setting**, not the theme. Windows picks Mica's dark or light
  shade from *Settings > Personalization > Colors*. Mica Light on a dark Windows still works, but
  looks best when the two match. Setting Zed's theme mode to `system` with a light and a dark Mica
  pair keeps them in step.
- **Mica only shows while the window is active.** Windows draws it as flat grey on a window in the
  background.
- **Acrylic is an approximation.** Zed themes can ask Windows for Mica, Mica Alt or a blur, but not
  for the Acrylic material itself, so this one is a blur with a tint close to Acrylic's.
- Needs a Zed build from late 2026 or later (Mica in themes arrived in September 2026).

## Build

The theme file is generated, so every theme stays in step:

```sh
python tools/build.py
```

Edit the materials and palettes at the top of `tools/build.py`, then rebuild. To try it in Zed, run
`zed: install dev extension` and pick this folder.

## License

MIT
