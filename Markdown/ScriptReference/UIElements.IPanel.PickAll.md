---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IPanel.PickAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IPanel.PickAll.html"
source_sha256: 7898b8e037112909ec6ac289d6832a7a9323c24ae8709a18ac49fecf26059a50
---

# [IPanel](UIElements.IPanel.md).PickAll

## Declaration

```csharp
public UIElements.VisualElement PickAll(Vector2 point,
List<VisualElement> picked);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | Coordinates in panel space. |
| picked | If not null, the list is cleared and filled with all VisualElements that overlap the specified point. |

### Returns

**VisualElement**
The top-most VisualElement overlapping the provided point. Null if none was found.

### Description

Finds all VisualElements overlapping the provided point.

It doesn't return the following:

- Invisible elements
- Elements with display style set to [DisplayStyle.None](UIElements.DisplayStyle.None.md)
- Elements with [pickingMode](UIElements.VisualElement-pickingMode.md) set to [PickingMode.Ignore](UIElements.PickingMode.Ignore.md)

Additional resources: [VisualElement.visible](UIElements.VisualElement-visible.md), [IStyle.display](UIElements.IStyle-display.md), [VisualElement.pickingMode](UIElements.VisualElement-pickingMode.md)
