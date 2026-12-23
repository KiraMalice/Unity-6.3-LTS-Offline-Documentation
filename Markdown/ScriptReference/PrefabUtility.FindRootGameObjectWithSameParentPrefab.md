---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.FindRootGameObjectWithSameParentPrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.FindRootGameObjectWithSameParentPrefab.html"
source_sha256: 497362c004b510447fc4d89d75e8927cce1de7006f6c8ed56ce1c25c14d67980
---

**Method group is Obsolete**

# [PrefabUtility](PrefabUtility.md).FindRootGameObjectWithSameParentPrefab

## Declaration

```csharp
Obsolete 


public static GameObject FindRootGameObjectWithSameParentPrefab(GameObject target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The GameObject to use in the search. |

### Returns

**GameObject**
The GameObject at the root of the Prefab.

### Description

Retrieves the topmost GameObject that has the same Prefab parent as `target`.

A Prefab internally consists of a Prefab object and the list of objects used for the Prefab. The Prefab object has a reference to the root GameObject. Also, if the Prefab is an instance, it contains a reference to the Prefab Asset it was created from and a list of the overrides (if any) on the instance.  
  
This method only returns a valid result when a Prefab instance, or a GameObject that has been disconnected from a Prefab is used.  
  
The method finds the Transform associated with the supplied target GameObject. It checks the parents of the Transform tree as long as the Transform was instantiated from the same Prefab Asset. Once it reaches the Transform that matches the Transform on the root GameObject of the Prefab Asset, it will stop and return the GameObject instance.  
  
This method is similar to PrefabUtility.FindPrefabRoot but it also works if the Prefab instance has been disconnected. This is useful if you have a disconnected Prefab instance and you want to reconnect it to the Prefab Asset.
