---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.Hierarchy.Remove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.Hierarchy.Remove.html"
source_sha256: 1a4f8080e0568df9e6d8ddd14c52cab55dc188695a3a75eee7d1ca7c9764e2bf
---

# [VisualElement.Hierarchy](UIElements.VisualElement.Hierarchy.md).Remove

## Declaration

```csharp
public void Remove(UIElements.VisualElement child);
```

### Description

Removes this child from the hierarchy.

This method will first calculate the index of the child, followed by calling the RemoveAt method to remove it from the hierarchy.
If the element is null or not present in the hierarchy, an exception will be thrown.
