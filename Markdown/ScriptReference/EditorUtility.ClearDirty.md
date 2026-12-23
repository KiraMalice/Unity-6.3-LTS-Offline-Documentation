---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.ClearDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.ClearDirty.html"
source_sha256: 4c5b27008d4211761e4356bc193a4426f10c22763490581376f3476367b80061
---

# [EditorUtility](EditorUtility.md).ClearDirty

## Declaration

```csharp
public static void ClearDirty(Object target);
```

### Description

Clear `target's` dirty flag.

Unity uses the dirty flag to find changed assets that must be saved to disk. Clear the dirty flag if you make changes to an asset that don't need to be saved, such as temporary changes that you subsequently revert.
