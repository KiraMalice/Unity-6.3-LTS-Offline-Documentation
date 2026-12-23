---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetAddedGameObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetAddedGameObjects.html"
source_sha256: 16d53e64b9a6dbdcf960459648eb1a988daca70d0cd50f26b0d9dff1a5638d78
---

# [PrefabUtility](PrefabUtility.md).GetAddedGameObjects

## Declaration

```csharp
public static List<AddedGameObject> GetAddedGameObjects(GameObject prefabInstance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prefabInstance | The Prefab instance to get information about. |

### Returns

**List<AddedGameObject>**
List of objects with information about added GameObjects.

### Description

Retrieves a list of PrefabUtility.AddedGameObject objects which contain information about added GameObjects on the Prefab instance.
