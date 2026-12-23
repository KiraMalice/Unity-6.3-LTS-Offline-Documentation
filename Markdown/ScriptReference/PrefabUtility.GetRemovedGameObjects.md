---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetRemovedGameObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetRemovedGameObjects.html"
source_sha256: fc1d62999551fef5671397b7c314a7126e31cf8adb2a9f03f53ab7f0e3757fa7
---

# [PrefabUtility](PrefabUtility.md).GetRemovedGameObjects

## Declaration

```csharp
public static List<RemovedGameObject> GetRemovedGameObjects(GameObject prefabInstance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prefabInstance | The Prefab instance to get information about. |

### Returns

**List<RemovedGameObject>**
List of objects with information about removed GameObjects.

### Description

Returns a list of objects with information about removed GameObject overrides on the Prefab instance.

Additional resources: [PrefabUtility.ApplyRemovedGameObject](PrefabUtility.ApplyRemovedGameObject.md), [PrefabUtility.RevertRemovedGameObject](PrefabUtility.RevertRemovedGameObject.md).
