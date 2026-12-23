---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.Overlay-minSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.Overlay-minSize.html"
source_sha256: 52610c13ad599ba94fca87f8043a5f9f76d68c6751f82b5c2bdeb1867cc2263f
---

# [Overlay](Overlays.Overlay.md).minSize

## Declaration

```csharp
public Vector2 minSize;
```

### Description

Minimum size of the Overlay.

Overlays can be resized. The minSize variable is the minimum width and height that the Overlay can be resized. This is typically a Vector2(4000,4000). If the axis of both the minSize and maxSize are set to 0, resizing is disabled for that axis.
