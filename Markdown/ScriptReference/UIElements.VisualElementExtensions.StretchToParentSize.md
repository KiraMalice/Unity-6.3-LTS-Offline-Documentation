---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElementExtensions.StretchToParentSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElementExtensions.StretchToParentSize.html"
source_sha256: dc7cf772355b941f112af74e3dd063b87434035cd84dba90964c291c68d6a4e0
---

# [VisualElementExtensions](UIElements.VisualElementExtensions.md).StretchToParentSize

## Declaration

```csharp
public static void StretchToParentSize(UIElements.VisualElement elem);
```

### Parameters

| Parameter | Description |
| --- | --- |
| elem | The element to be aligned with its parent |

### Description

Aligns a VisualElement's left, top, right and bottom edges with the corresponding edges of its parent.

This method provides a way to set the following styles in one operation:
- [IStyle.position](UIElements.IStyle-position.md) is set to [Position.Absolute](UIElements.Position.Absolute.md)
- [IStyle.left](UIElements.IStyle-left.md) is set to 0
- [IStyle.top](UIElements.IStyle-top.md) is set to 0
- [IStyle.right](UIElements.IStyle-right.md) is set to 0
- [IStyle.bottom](UIElements.IStyle-bottom.md) is set to 0
