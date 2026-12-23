---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.InstantiateGameObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.InstantiateGameObjects.html"
source_sha256: bf25d8029e9cd5cb2b0c01c30242b29dbd35fd0af78cec274a9e4b1e678b9de4
---

# [GameObject](GameObject.md).InstantiateGameObjects

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
Obsolete 


public static void InstantiateGameObjects(int sourceInstanceID,
int count,
NativeArray<int> newInstanceIDs,
NativeArray<int> newTransformInstanceIDs,
SceneManagement.Scene destinationScene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sourceInstanceID | The instance ID of the GameObject to create additional instances of. |
| count | The number of instances of the GameObject to create. |
| newInstanceIDs | Pre-allocated NativeArray to populate with the instance IDs of the new GameObjects. Must be the same size as `count`. |
| newTransformInstanceIDs | Pre-allocated NativeArray to populate with the instance IDs of the Transforms of the new GameObjects. Must be the same size as `count`. |
| destinationScene | The Scene to place the instantiated GameObjects into. If default, then the GameObjects will be added to the currently active Scene. |

### Description

Creates a specified number of instances of a GameObject identified by its instance ID and populates NativeArrays with the instance IDs of the new GameObjects and their Transform components.

Use `InstantiateGameObjects` to instantiate multiple GameObjects as a batch. An instance ID can be resolved to an object using Resources.InstanceIDToObject.

```csharp
using System;
using Unity.Collections;
using UnityEngine;

public class InstantiateInstanceID : MonoBehaviour
{
public GameObject prefab;
public int count = 100;

    int m_InstanceID;
    NativeArray<int> m_InstanceIds;
    NativeArray<int> m_TransformIds;
    
    void Start()
    {
        m_InstanceID = prefab.GetInstanceID();
        m_InstanceIds = new NativeArray<int>(count, Allocator.Persistent);
        m_TransformIds = new NativeArray<int>(count, Allocator.Persistent);
        
        GameObject.InstantiateGameObjects(m_InstanceID, count, m_InstanceIds,m_TransformIds );
    }

    void OnDestroy()
    {
        m_InstanceIds.Dispose();
        m_TransformIds.Dispose();
    }
}
```

Additional resources: [GameObject.SetGameObjectsActive](GameObject.SetGameObjectsActive.md), Resources.InstanceIDToObject
