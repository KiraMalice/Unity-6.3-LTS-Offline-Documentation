---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.CreateEmptyPrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.CreateEmptyPrefab.html"
source_sha256: 52e13b51a07eaf9b7b215195e2db3e8331a8f4dd108a75e08c713d459c885ae7
---

**Method group is Obsolete**

# [PrefabUtility](PrefabUtility.md).CreateEmptyPrefab

## Declaration

```csharp
Obsolete 


public static Object CreateEmptyPrefab(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The asset path to use for the new empty Prefab. |

### Returns

**Object**
A reference to the new Prefab Asset.

### Description

Creates an empty Prefab at given path.

If a Prefab at the path already exists it will be deleted and replaced with an empty Prefab.
Returns a reference to the Prefab.
