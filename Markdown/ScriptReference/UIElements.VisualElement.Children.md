---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.Children.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.Children.html"
source_sha256: 6570e00cbfe6128a0a544a3e73a10d2224d886e069e0ee58ec6086385f7e409c
---

# [VisualElement](UIElements.VisualElement.md).Children

## Declaration

```csharp
public IEnumerable<VisualElement> Children();
```

### Description

Returns the elements from its contentContainer.

The elements returned by this method are the logical children of the element.
This might differ from the physical children of the element if the element's contentContainer
property doesn't return the element itself. For more information, refer to [VisualElement.contentContainer](UIElements.VisualElement-contentContainer.md).  
  
 To access the physical children of the element, use [VisualElement.Hierarchy.Children](UIElements.VisualElement.Hierarchy.Children.md).
  
  
Additional resources: [VisualElement.contentContainer](UIElements.VisualElement-contentContainer.md), [VisualElement.hierarchy](UIElements.VisualElement-hierarchy.md)
