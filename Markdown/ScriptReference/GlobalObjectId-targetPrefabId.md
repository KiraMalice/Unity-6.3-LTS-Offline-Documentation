---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId-targetPrefabId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId-targetPrefabId.html"
source_sha256: 9585c76db5b6bd62baa96ce65a35f863195b50428e54094f858936281989537d
---

# [GlobalObjectId](GlobalObjectId.md).targetPrefabId

## Declaration

```csharp
public ulong targetPrefabId;
```

### Description

The ID of the prefab instance that contains the referenced object.

Adding a new prefab instance to a scene creates a new instance of every object the prefab contains, including every GameObject. The GameObject inside a prefab instance doesn't have its own stable local file ID and a single prefab can be instantiated multiple times in a scene. Therefore, to reliably identify a GameObject that's part of a prefab requires both the local file ID of the original version of the GameObject (GameObject.targetObjectId) and the ID of the particular prefab instance it belongs to (`targetPrefabId`).  
  
For more information on creating prefab instances, refer to [Creating Prefabs](../Manual/CreatingPrefabs.md) in the Manual.  
  
The `targetPrefabId` constitutes the `{p}` element in the string representation of a `GlobalObjectId`, the format of which is:  
  
`GlobalObjectId_V1-{i}-{a}-{l}-{p}`  
  
Additional resources: [PrefabUtility.IsPartOfAnyPrefab](PrefabUtility.IsPartOfAnyPrefab.md)
