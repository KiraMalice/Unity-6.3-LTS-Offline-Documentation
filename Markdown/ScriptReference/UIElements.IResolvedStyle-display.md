---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IResolvedStyle-display.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IResolvedStyle-display.html"
source_sha256: f9965548cda8d08554c8aeae2f0c099520eb607dd97b632689213d10d696d161
---

# [IResolvedStyle](UIElements.IResolvedStyle.md).display

## Declaration

```csharp
public UIElements.DisplayStyle display;
```

### Description

Defines how an element is displayed in the layout.

Unlike the visibility property, this property affects the layout of the element.
This is a convenient way to hide an element without removing it from the hierarchy
(when using the [DisplayStyle.None](UIElements.DisplayStyle.None.md)).
Elements with a display style of [DisplayStyle.None](UIElements.DisplayStyle.None.md) are ignored by pointer events
and by [IPanel.Pick](UIElements.IPanel.Pick.md).
