---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.ClearClassList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.ClearClassList.html"
source_sha256: 26f47cae3589ed3a3451d94a043e993659966a09f4393e9740d518c2e3e8cf81
---

# [VisualElement](UIElements.VisualElement.md).ClearClassList

## Declaration

```csharp
public void ClearClassList();
```

### Description

Removes all classes from the class list of this element.
AddToClassList

This method might cause unexpected results for built-in Unity elements,
since they might rely on classes to be present in their list to function.
