---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.Overlay.CreateContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.Overlay.CreateContent.html"
source_sha256: 7726686317a407353ce974e7777aa6e3135fb4acfe5f526ee4311af359b9f053
---

# [Overlay](Overlays.Overlay.md).CreateContent

## Declaration

```csharp
public UIElements.VisualElement CreateContent(Overlays.Layout requestedLayout);
```

### Parameters

| Parameter | Description |
| --- | --- |
| requestedLayout | The layout that contents should be styled to match. |

### Returns

**VisualElement**
A new Visual Element containing the contents of the Overlay.

### Description

Creates a new VisualElement containing the contents of this Overlay.

If the requestedLayout cannot be used, then the system uses another layout. If the layout is not able to be created, the default Panel layout content is returned.
