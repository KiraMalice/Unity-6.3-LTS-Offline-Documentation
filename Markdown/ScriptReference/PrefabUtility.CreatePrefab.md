---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.CreatePrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.CreatePrefab.html"
source_sha256: b16d5f4c7b9278a7f4b9db734bb5e0f513f98951119fe86996e1fee21d389f62
---

**Method group is Obsolete**

# [PrefabUtility](PrefabUtility.md).CreatePrefab

## Declaration

```csharp
Obsolete 


public static GameObject CreatePrefab(string path,
GameObject go);
```

## Declaration

```csharp
Obsolete 


public static GameObject CreatePrefab(string path,
GameObject go,
ReplacePrefabOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path where the Prefab is saved. |
| go | The GameObject that you want to create a Prefab from. |

### Returns

**GameObject**
A reference to the created Prefab.

### Description

Creates a Prefab from a game object hierarchy.

Use this to create a Prefab from a GameObject in the hierarchy, and give it a path to save the Prefab in.
