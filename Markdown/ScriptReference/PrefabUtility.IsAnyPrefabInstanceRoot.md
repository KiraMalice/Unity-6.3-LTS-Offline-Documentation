---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsAnyPrefabInstanceRoot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsAnyPrefabInstanceRoot.html"
source_sha256: ece97a970a70529388c0ed721938fa38edfde237fb5ae56a9c1c8097956adaab
---

# [PrefabUtility](PrefabUtility.md).IsAnyPrefabInstanceRoot

## Declaration

```csharp
public static bool IsAnyPrefabInstanceRoot(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The GameObject to check. |

### Returns

**bool**
True if the GameObject is the root GameObject of any Prefab instance.

### Description

Is the GameObject the root of any Prefab instance?

Returns true if the GameObject is the root GameObject of a Prefab instance or the root GameObject of a nested Prefab.  
  
This also returns true for a root GameObject of a nested Prefab instance inside a Prefab Asset.  
  
The method return false for the root GameObject of a Prefab Asset itself, except if it’s a Prefab Variant, in which case it returns true.  
  
![](../../StaticFiles/ScriptRefImages/PrefabInstanceRoots.png)  
*Overview of which objects are Prefab instance roots.*  
  
Additional resources: [IsOutermostPrefabInstanceRoot](PrefabUtility.IsOutermostPrefabInstanceRoot.md).
