---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Canvas-sortingOrder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Canvas-sortingOrder.html"
source_sha256: 7147745f5ba5e599979eed2ff0a9fbbdc549818cb346a87810893b125e802d56
---

# [Canvas](Canvas.md).sortingOrder

## Declaration

```csharp
public int sortingOrder;
```

### Description

Canvas' order within a sorting layer.

When comparing canvases in the same sorting layer, the one with a higher sorting order is displayed above the one with a lower sorting order.
**Note**: Internally the value is stored as a signed 16-bit integer (short) and is constrained within the range of `-32,768` to `32,767`.
See [Renderer](Renderer.md).
