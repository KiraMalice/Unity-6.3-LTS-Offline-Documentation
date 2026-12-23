---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-style.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-style.html"
source_sha256: 21b2d42151e76e980d4d6d7ce460cf6459b708c8b3b8c2bceff4bd82babec027
---

# [VisualElement](UIElements.VisualElement.md).style

## Declaration

```csharp
public UIElements.IStyle style;
```

### Description

Sets the style values on a [VisualElement](UIElements.VisualElement.md).

The returned style data, computed from USS files or inline styles written to this object
in C#, doesn't represent the fully resolved styles, such as the final height and width of
a VisualElement.
To access these fully resolved styles, use resolvedStyle.
  
  
For information about how to use this property and all the supported USS properties, refer to the
[Apply styles in C# scripts](../Manual/UIE-apply-styles-with-csharp.md) and
[USS properties reference](../Manual/UIE-USS-Properties-Reference.md) manual pages.
  
  
Additional resources: [VisualElement.resolvedStyle](UIElements.VisualElement-resolvedStyle.md), [VisualElement.customStyle](UIElements.VisualElement-customStyle.md), [StyleSheet](UIElements.StyleSheet.md)

```csharp
 // Set the background color of the element to red.
 element.style.backgroundColor = Color.red;
```
