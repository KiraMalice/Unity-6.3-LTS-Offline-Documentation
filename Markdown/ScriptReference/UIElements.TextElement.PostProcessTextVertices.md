---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextElement.PostProcessTextVertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextElement.PostProcessTextVertices.html"
source_sha256: 3208de6b22f6c36b0fcef3a936b847df961470bd40cc1c4f426cee9f014613b5
---

# [TextElement](UIElements.TextElement.md).PostProcessTextVertices

## Declaration

```csharp
public Action<GlyphsEnumerable> PostProcessTextVertices;
```

### Description

Callback fired after UI Toolkit has generated the vertex data for a
[TextElement](UIElements.TextElement.md) and before the geometry is sent to the renderer.
Use it to inspect or modify each glyph’s quad (position, tint, UVs, etc.) to
implement custom per‑glyph effects.
