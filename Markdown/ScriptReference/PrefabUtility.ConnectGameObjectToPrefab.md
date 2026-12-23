---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ConnectGameObjectToPrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ConnectGameObjectToPrefab.html"
source_sha256: 8fcee5eb966abf65d6d00ad9193c826501c561fb6ee864aacf7f32cb7a8f0f39
---

**Method group is Obsolete**

# [PrefabUtility](PrefabUtility.md).ConnectGameObjectToPrefab

## Declaration

```csharp
Obsolete 


public static GameObject ConnectGameObjectToPrefab(GameObject go,
GameObject sourcePrefab);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | The disconnected GameObject that you want to reconnect. |
| sourcePrefab | The source Prefab to connect to the GameObject. |

### Description

Connects the source Prefab to the game object.

This method allows you to reconnect a GameObject to its source Prefab, when it has become disconnected. Prior to 2018.3 it was possible for Prefab instances to become disconnected from their source Prefab. This method fixes that connection. From 2018.3 onwards, Prefabs cannot become disconnected, so this method exists only to correct problems that may exist in projects created in earlier versions of Unity.
