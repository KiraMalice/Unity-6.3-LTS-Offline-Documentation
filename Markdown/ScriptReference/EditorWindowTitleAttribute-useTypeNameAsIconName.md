---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindowTitleAttribute-useTypeNameAsIconName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindowTitleAttribute-useTypeNameAsIconName.html"
source_sha256: 6a31bfeb65a91c7b651e8ed20a95a2f4d9c1fd261fdac801421b54900804ff6c
---

# [EditorWindowTitleAttribute](EditorWindowTitleAttribute.md).useTypeNameAsIconName

## Declaration

```csharp
public bool useTypeNameAsIconName;
```

### Description

When set to true Unity sets the window's icon name to be the same as its type name.

This is useful for common window types that are likely to have icons already. For example, if your window is an InspectorWindow, you can set this property to true to use the Unity Inspector window icon automatically.
