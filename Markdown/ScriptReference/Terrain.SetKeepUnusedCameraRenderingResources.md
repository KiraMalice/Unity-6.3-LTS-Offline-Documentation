---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain.SetKeepUnusedCameraRenderingResources.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain.SetKeepUnusedCameraRenderingResources.html"
source_sha256: 2cb19eb3843a77879ef1094e106062ebc5e6c9d3825e9bce33bd2e10ee95b796
---

# [Terrain](Terrain.md).SetKeepUnusedCameraRenderingResources

## Declaration

```csharp
public void SetKeepUnusedCameraRenderingResources(EntityId cameraEntityId,
bool keepUnused);
```

## Declaration

```csharp
Obsolete 


public void SetKeepUnusedCameraRenderingResources(int cameraInstanceID,
bool keepUnused);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cameraInstanceID | The InstanceID of the camera for which freeUnusedRenderingResources is being set. See [Object.GetInstanceID](Object.GetInstanceID.md). |
| freeUnusedRenderingResources | The value to set to this camera's freeUnusedRenderingResources flag. |
| cameraEntityId | The EntityId of the camera for which freeUnusedRenderingResources is being set. See [Object.GetEntityId](Object.GetEntityId.md). |

### Description

Defines whether Unity cleans up rendering resources for a given Camera during garbage collection.

Each Camera has its own `KeepUnusedRenderingResources` setting, which is `false` by default. Unity uses this per-Camera setting in combination with the Terrain's overall `KeepUnusedRenderingResources` setting. If either setting is `true`, Unity preserves all rendering resources regardless of how long they've remained unused.  
  
Additional resources: [Terrain.GetKeepUnusedCameraRenderingResources](Terrain.GetKeepUnusedCameraRenderingResources.md), [Terrain.keepUnusedRenderingResources](Terrain-keepUnusedRenderingResources.md).
