---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsSceneExtensions2D.GetPhysicsScene2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsSceneExtensions2D.GetPhysicsScene2D.html"
source_sha256: 2c80356adb969c4025681de5669f4ff31b4fe5552b8aa5cbb7ff285584e5b9fd
---

# [PhysicsSceneExtensions2D](PhysicsSceneExtensions2D.md).GetPhysicsScene2D

## Declaration

```csharp
public static PhysicsScene2D GetPhysicsScene2D(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The Scene from which to return the 2D physics Scene. |

### Returns

**PhysicsScene2D**
The 2D physics Scene used by the Scene.

### Description

An extension method that returns the 2D physics Scene from the Scene.

Returns the [PhysicsScene2D](PhysicsScene2D.md) that is assigned to the selected [Scene](SceneManagement.Scene.md). The [Scene](SceneManagement.Scene.md) may have created its own local 2D physics Scene in which case this provides access to that. Alternately the [Scene](SceneManagement.Scene.md) may be using the default 2D physics Scene ([Physics2D.defaultPhysicsScene](Physics2D-defaultPhysicsScene.md)) in which case that will be returned instead.  
  
Additional resources: [PhysicsScene2D](PhysicsScene2D.md) and [Scene](SceneManagement.Scene.md).
