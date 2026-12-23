---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsOutermostPrefabInstanceRoot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsOutermostPrefabInstanceRoot.html"
source_sha256: 840a3bc35ed3973c1c726f43d1dad0b4903f0398672d3fec5cfba674c65db6f9
---

# [PrefabUtility](PrefabUtility.md).IsOutermostPrefabInstanceRoot

## Declaration

```csharp
public static bool IsOutermostPrefabInstanceRoot(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The GameObject to check. |

### Returns

**bool**
True if the GameObject is an outermost Prefab instance root.

### Description

Returns true if the given GameObject is an outermost Prefab instance root.

Returns true if the GameObject is the root GameObject of a Prefab instance, which is not itself part of another Prefab instance.  
  
This also returns true for outermost Prefab instance roots inside a Prefab Asset. Note that a Prefab Asset is not in itself a Prefab instance, but it may contain Prefab instances.  
  
If the GameObject is a Prefab instance root which is an added GameObject to another Prefab instance, it will return true, since it is not itself part of another Prefab instance.  
  
The method will return false if the given object is not part of a Prefab instance. This includes GameObjects that have been added and not applied to a Prefab instance.  
  
![](../../StaticFiles/ScriptRefImages/PrefabInstanceRoots.png)  
*Overview of which objects are Prefab instance roots.*  
  
In the editor, outermost Prefab instance roots have the Overrides dropdown, whereas other Prefab instance roots don’t.  
  
Additional resources: [IsAnyPrefabInstanceRoot](PrefabUtility.IsAnyPrefabInstanceRoot.md).
