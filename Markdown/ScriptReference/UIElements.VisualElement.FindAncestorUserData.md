---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.FindAncestorUserData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.FindAncestorUserData.html"
source_sha256: 9843b9a91b4b08896e554f2b7f813a2394cac9a2042e08aa97957dcf3c2bd08c
---

# [VisualElement](UIElements.VisualElement.md).FindAncestorUserData

## Declaration

```csharp
public object FindAncestorUserData();
```

### Description

Searches up the hierarchy of this VisualElement and retrieves stored userData, if any is found.

This ignores the current userData and returns the first parent's non-null userData.
