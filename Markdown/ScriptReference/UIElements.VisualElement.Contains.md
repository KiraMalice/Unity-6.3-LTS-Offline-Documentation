---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.Contains.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.Contains.html"
source_sha256: 0a38b312a0c501f9879567540a7db981943297270b6021c0e8abaa4ac8d75b10
---

# [VisualElement](UIElements.VisualElement.md).Contains

## Declaration

```csharp
public bool Contains(UIElements.VisualElement child);
```

### Parameters

| Parameter | Description |
| --- | --- |
| child | The child element to test against. |

### Returns

**bool**
Returns true if this element is a ancestor of the child element, false otherwise.

### Description

Checks if this element is an ancestor of the specified child element.

This method "walks up" the hierarchy of the child element until it reaches this element or the root of the visual tree.
