---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.Remove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.Remove.html"
source_sha256: defebdcdff20653a7e1e59afbba8dc9fff2ef9f3a2c043165aac6a8748ccde08
---

# [VisualElement](UIElements.VisualElement.md).Remove

## Declaration

```csharp
public void Remove(UIElements.VisualElement element);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | The child to be removed. |

### Description

Removes this child from the hierarchy of its contentContainer.

If the child is not found in the hierarchy, an ArgumentException will be thrown.
