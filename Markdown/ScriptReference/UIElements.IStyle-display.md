---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IStyle-display.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IStyle-display.html"
source_sha256: 1875422f28bdd2b516232ac17df496cfa19ac965355347b9d447a514611ab8c0
---

# [IStyle](UIElements.IStyle.md).display

## Declaration

```csharp
public StyleEnum<DisplayStyle> display;
```

### Description

Defines how an element is displayed in the layout.

Unlike the visibility property, this property affects the layout of the element.
This is a convenient way to hide an element without removing it from the hierarchy
(when using the [DisplayStyle.None](UIElements.DisplayStyle.None.md)).
Elements with a display style of [DisplayStyle.None](UIElements.DisplayStyle.None.md) are ignored by pointer events
and by [IPanel.Pick](UIElements.IPanel.Pick.md).
