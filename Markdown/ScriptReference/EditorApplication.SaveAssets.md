---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.SaveAssets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.SaveAssets.html"
source_sha256: 7bbad6ba959a1b04845ac836ed6dde88e61046f3b83ca2ffed8b837b9906d6ac
---

**Removed**

# [EditorApplication](EditorApplication.md).SaveAssets

## Declaration

```csharp
Obsolete 


public static void SaveAssets();
```

### Description

Saves all serializable assets that have not yet been written to disk (eg. Materials).

Also makes sure the asset database is written.
This function does the same thing as [AssetDatabase.SaveAssets](AssetDatabase.SaveAssets.md) with the exception that it is allowed to be called during serialization, and the AssetDatabase function is not.
