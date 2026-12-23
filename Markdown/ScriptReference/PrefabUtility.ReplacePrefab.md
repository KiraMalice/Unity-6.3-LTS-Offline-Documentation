---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ReplacePrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ReplacePrefab.html"
source_sha256: 3f21924b4547e12529e7c21efdb49a560bff37514dbff76579a9cbe69a394527
---

**Method group is Obsolete**

# [PrefabUtility](PrefabUtility.md).ReplacePrefab

## Declaration

```csharp
Obsolete 


public static GameObject ReplacePrefab(GameObject go,
Object targetPrefab);
```

## Declaration

```csharp
Obsolete 


public static GameObject ReplacePrefab(GameObject go,
Object targetPrefab,
ReplacePrefabOptions replaceOptions);
```

### Description

Replaces the `targetPrefab` with a copy of the game object hierarchy `go`.

Returns the Prefab game object after it has been created.
If `connectToPrefab` is enabled `go` will be made an instance of the created Prefab.
