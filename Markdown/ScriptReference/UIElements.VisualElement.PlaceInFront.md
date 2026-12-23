---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.PlaceInFront.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.PlaceInFront.html"
source_sha256: ced8287a027e62e642834feef6fa49fa8da02280e438d285baa581132486934b
---

# [VisualElement](UIElements.VisualElement.md).PlaceInFront

## Declaration

```csharp
public void PlaceInFront(UIElements.VisualElement sibling);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sibling | The sibling element. |

### Description

Places this element right after the sibling element in their parent children list. If the element and the sibling position overlap, the element will be visually in front of its sibling.

The elements must be siblings.
