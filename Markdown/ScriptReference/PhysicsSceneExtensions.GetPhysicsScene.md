---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsSceneExtensions.GetPhysicsScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsSceneExtensions.GetPhysicsScene.html"
source_sha256: 5757c48afcd236fdc2bda10ba23a981f59523c6daddd7438fda8ebbff080f70c
---

# [PhysicsSceneExtensions](PhysicsSceneExtensions.md).GetPhysicsScene

## Declaration

```csharp
public static PhysicsScene GetPhysicsScene(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The Scene from which to return the 3D physics Scene. |

### Returns

**PhysicsScene**
The 3D physics Scene used by the Scene.

### Description

An extension method that returns the 3D physics Scene from the Scene.

Returns the [PhysicsScene](PhysicsScene.md) that is assigned to the selected [Scene](SceneManagement.Scene.md). The [Scene](SceneManagement.Scene.md) may have created its own local 3D physics Scene in which case this provides access to that. Alternately the [Scene](SceneManagement.Scene.md) may be using the default 3D physics Scene ([Physics.defaultPhysicsScene](Physics-defaultPhysicsScene.md)) in which case that will be returned instead.  
  
Additional resources: [PhysicsScene](PhysicsScene.md) and [Scene](SceneManagement.Scene.md).
