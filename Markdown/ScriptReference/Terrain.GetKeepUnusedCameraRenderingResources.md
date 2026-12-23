---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain.GetKeepUnusedCameraRenderingResources.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain.GetKeepUnusedCameraRenderingResources.html"
source_sha256: 54df0ede00ad562b453d7e6f4e2aa248f6f2e1ec75cd90cde0320203b603189c
---

# [Terrain](Terrain.md).GetKeepUnusedCameraRenderingResources

## Declaration

```csharp
public bool GetKeepUnusedCameraRenderingResources(EntityId cameraEntityId);
```

## Declaration

```csharp
Obsolete 


public bool GetKeepUnusedCameraRenderingResources(int cameraInstanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cameraInstanceID | The InstanceID of the camera being queried. See [Object.GetInstanceID](Object.GetInstanceID.md). |
| cameraEntityId | The EntityId of the camera being queried. See [Object.GetEntityId](Object.GetEntityId.md). |

### Returns

**bool**
Returns `true` if all rendering resources for the given camera are saved regardless of usage. Returns `false` if garbage collection is allowed to free unused resources.

### Description

Each Camera has its own `KeepUnusedRenderingResources` setting, which is `false` by default. Unity uses this per-Camera setting in combination with the Terrain's overall `KeepUnusedRenderingResources` setting. If either setting is `true`, Unity preserves all rendering resources regardless of how long they've remained unused.

Additional resources: [Terrain.SetKeepUnusedCameraRenderingResources](Terrain.SetKeepUnusedCameraRenderingResources.md), [Terrain.keepUnusedRenderingResources](Terrain-keepUnusedRenderingResources.md).
