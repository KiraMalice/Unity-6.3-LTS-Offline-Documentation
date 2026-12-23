---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-layout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-layout.html"
source_sha256: 489ed2b68c29e3e0fe2f47e5b801aca4e50c1628369e8d424e92589d13d3d67b
---

# [VisualElement](UIElements.VisualElement.md).layout

## Declaration

```csharp
public Rect layout;
```

### Description

The position and size of the VisualElement relative to its parent, as computed by the layout system. (Read Only)

Before reading from this property, add it to a panel and wait for one frame to ensure that the element layout is computed.
After the layout is computed, a [GeometryChangedEvent](UIElements.GeometryChangedEvent.md) will be sent on this element.
