---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextElement.Glyph.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextElement.Glyph.html"
source_sha256: 3e145dee74fc95b787c2c6c0a5c6fc197e50f100fba69ecb345a633d32a2fe51
---

# Glyph

struct in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Encapsulates a single glyph rendered inside a [TextElement](UIElements.TextElement.md) mesh.
A glyph is a quad made of four vertices, laid out clockwise:
bottom‑left → top‑left → top‑right → bottom‑right

Each [Vertex](UIElements.Vertex.md) stores:

- Position – 3‑D coordinates
- Color – per‑vertex tint
- UV0 (x,y) – location of the glyph in the atlas texture
- UV2.x – index of the texture slice inside a texture‑atlas array
- UV2.y – SDF scale (negative values indicate bold weight)

### Properties

| Property | Description |
| --- | --- |
| [vertices](UIElements.TextElement.Glyph-vertices.md) | Four vertices that describe the glyph’s quad in BL‑TL‑TR‑BR order. |
