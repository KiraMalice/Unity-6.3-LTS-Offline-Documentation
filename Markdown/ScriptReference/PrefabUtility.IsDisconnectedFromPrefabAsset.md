---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsDisconnectedFromPrefabAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsDisconnectedFromPrefabAsset.html"
source_sha256: ffdc4bb7d225adf48ec0a4b4f275ba0a8403f470857cafefd8f220e9a4e7bbc0
---

**Method group is Obsolete**

# [PrefabUtility](PrefabUtility.md).IsDisconnectedFromPrefabAsset

## Declaration

```csharp
Obsolete 


public static bool IsDisconnectedFromPrefabAsset(Object componentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | The object to check. Must be a GameObject or component. |

### Returns

**bool**
True if the instance is disconnected.

### Description

Returns true if the given object is part of an instance where the PrefabInstance object is missing but the given object has a valid corresponding object.

The disconnected Prefab workflows have been removed from Unity because of ambiguity when it comes to nesting and variants. However, disconnected Prefab instances are still common when upgrading Prefabs from projects originating from versions of Unity prior to the introduction of improved Prefab workflows.  
  
If you have disconnected Prefabs you should consider unpacking them completely or turnning them back into connected Prefab instances by reverting the instances.
