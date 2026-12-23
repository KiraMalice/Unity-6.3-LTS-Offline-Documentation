---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.ToggleInClassList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.ToggleInClassList.html"
source_sha256: e055465489b71e2e4ff491c2487df1bea9b03e4ff072fe9cf69b347a49e087fd
---

# [VisualElement](UIElements.VisualElement.md).ToggleInClassList

## Declaration

```csharp
public void ToggleInClassList(string className);
```

### Parameters

| Parameter | Description |
| --- | --- |
| className | The class name to add or remove from the class list. |

### Description

Toggles between adding and removing the given class name from the class list.

Checks for the given class name in the element class list. If the class name is found, it is removed from the class list. If the class name is not found, the class name is added to the class list.
