---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UsageHints.DynamicColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UsageHints.DynamicColor.html"
source_sha256: 995fc14c043be543b16b26f835a62d895242f369122b88b12326b41894167bc1
---

# [UsageHints](UIElements.UsageHints.md).DynamicColor

## Declaration

```csharp

```

### Description

Optimizes rendering of a [VisualElement](UIElements.VisualElement.md) for frequent color changes, such as a built-in style color being animated.

This option fetches color from a GPU buffer to prevent re-tessellating geometry or CPU updates when colors change.  
  
 Apply this option on a VisualElement that changes any of the following style properties:

- `background-color`
- `border-color`
- `color`
- `border-bottom-color`
- `border-left-color`
- `border-right-color`
- `border-top-color`
- `text-color`
- `unity-background-image-tint-color`
