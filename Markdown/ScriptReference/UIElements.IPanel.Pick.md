---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IPanel.Pick.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IPanel.Pick.html"
source_sha256: 4993c1d3206d03478cc4491c9a4d06f60a09887340e02773131070ba1394907e
---

# [IPanel](UIElements.IPanel.md).Pick

## Declaration

```csharp
public UIElements.VisualElement Pick(Vector2 point);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | Coordinates in panel space. |

### Returns

**VisualElement**
The top-most VisualElement overlapping the provided point. Null if none was found.

### Description

Finds the top-most VisualElement overlapping the provided point.

It doesn't return the following:

- Invisible elements
- Elements with display style set to [DisplayStyle.None](UIElements.DisplayStyle.None.md)
- Elements with [pickingMode](UIElements.VisualElement-pickingMode.md) set to [PickingMode.Ignore](UIElements.PickingMode.Ignore.md)

Additional resources: [VisualElement.visible](UIElements.VisualElement-visible.md), [IStyle.display](UIElements.IStyle-display.md), [VisualElement.pickingMode](UIElements.VisualElement-pickingMode.md)
