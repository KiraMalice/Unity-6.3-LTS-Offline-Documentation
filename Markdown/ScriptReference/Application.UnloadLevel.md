---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.UnloadLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.UnloadLevel.html"
source_sha256: f82b7e11ed01a225771583880af491c4093b166323fc7ce27eb28eab0fe6d007
---

**Method group is Obsolete**

# [Application](Application.md).UnloadLevel

## Declaration

```csharp
Obsolete 


public static bool UnloadLevel(int index);
```

## Declaration

```csharp
Obsolete 


public static bool UnloadLevel(string scenePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Index of the Scene in the PlayerSettings to unload. |
| scenePath | Name of the Scene to Unload. |

### Returns

**bool**
Returns true, if the Scene is unloaded.

### Description

Unloads all GameObject associated with the given Scene. Assets are currently not unloaded to free up asset memory call `Resources.UnloadAllUnusedAssets`.
