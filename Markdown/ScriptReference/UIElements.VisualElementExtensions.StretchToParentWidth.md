---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElementExtensions.StretchToParentWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElementExtensions.StretchToParentWidth.html"
source_sha256: fcbba74e55bdfbb12d36700c2db397d92f03a4231731158a05869aca8758c242
---

# [VisualElementExtensions](UIElements.VisualElementExtensions.md).StretchToParentWidth

## Declaration

```csharp
public static void StretchToParentWidth(UIElements.VisualElement elem);
```

### Parameters

| Parameter | Description |
| --- | --- |
| elem | The element to be aligned with its parent |

### Description

Aligns a VisualElement's left and right edges with the corresponding edges of its parent.

This method provides a way to set the following styles in one operation:
- [IStyle.position](UIElements.IStyle-position.md) is set to [Position.Absolute](UIElements.Position.Absolute.md)
- [IStyle.left](UIElements.IStyle-left.md) is set to 0
- [IStyle.right](UIElements.IStyle-right.md) is set to 0
