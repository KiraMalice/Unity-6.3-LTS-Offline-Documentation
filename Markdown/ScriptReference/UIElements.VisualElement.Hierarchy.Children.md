---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.Hierarchy.Children.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.Hierarchy.Children.html"
source_sha256: 82df8c06de72af59b4be750d4cbec076383d9c1b6de0081cef2468ade3f1d8c3
---

# [VisualElement.Hierarchy](UIElements.VisualElement.Hierarchy.md).Children

## Declaration

```csharp
public IEnumerable<VisualElement> Children();
```

### Description

Returns the physical children of the element.

This might differ from the logical children of the element if the element's contentContainer
property doesn't return the element itself. For more information, refer to [VisualElement.contentContainer](UIElements.VisualElement-contentContainer.md).
