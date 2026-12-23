---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.Overlay-maxSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.Overlay-maxSize.html"
source_sha256: bfe40e3e8a6845e2d0e92612d9ef10b5b6bf4246413c03e85ff778278352f0ee
---

# [Overlay](Overlays.Overlay.md).maxSize

## Declaration

```csharp
public Vector2 maxSize;
```

### Description

Maximum size of the Overlay.

Overlays can be resized. The maxSize variable is the maximum width and height that the Overlay can be resized. This is typically a Vector2(4000,4000). If the axis of both the minSize and maxSize are set to 0, resizing is disabled for that axis.
