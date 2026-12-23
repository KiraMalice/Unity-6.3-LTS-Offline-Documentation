---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-customStyle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-customStyle.html"
source_sha256: 331b05ac3e63018a38cf9cc0991b4caa83af6e384f1456a002f90c2aa3892497
---

# [VisualElement](UIElements.VisualElement.md).customStyle

## Declaration

```csharp
public UIElements.ICustomStyle customStyle;
```

### Description

The custom style properties accessor of a [VisualElement](UIElements.VisualElement.md) (Read Only).

To get the custom styles properties of an element, call the [ICustomStyle.TryGetValue](UIElements.ICustomStyle.TryGetValue.md)
method to query the returned object of this property.
  
  
For more information about how to use this property, refer to the
[Get custom styles](../Manual/UIE-get-custom-styles.md) manual page.
  
  
For a list of all the supported style properties, refer
to the [USS properties reference](../Manual/UIE-USS-Properties-Reference.md) manual page.
  
  
Additional resources: [VisualElement.style](UIElements.VisualElement-style.md), [VisualElement.resolvedStyle](UIElements.VisualElement-resolvedStyle.md)
