---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.LocalPhysicsMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.LocalPhysicsMode.html"
source_sha256: c7182015cd17a239471873f85ba91b869ed9c9a9ffc181287453be5ddee19ffb
---

# LocalPhysicsMode

enumeration

## Declaration

```csharp

```

### Description

Provides options for 2D and 3D local physics.

By default, when a [Scene](SceneManagement.Scene.md) is created or loaded, any 2D or 3D physics component added to a GameObject within the Scene is added to the default physics Scene. Each [Scene](SceneManagement.Scene.md) however has the ability to create and own its own (local) 2D and/or 3D physics Scene. This option can be used when creating or loading a Scene to specify whether a 2D and/or 3D physics Scene should be created.  
  
When a [Scene](SceneManagement.Scene.md) creates its own 2D and/or 3D physics Scene, the lifetime of the physics Scene(s) is the same as the [Scene](SceneManagement.Scene.md) i.e. if the [Scene](SceneManagement.Scene.md) is destroyed/unloaded then so are any created physics Scenes.  
  
Additional resources: [CreateSceneParameters](SceneManagement.CreateSceneParameters.md), [LoadSceneParameters](SceneManagement.LoadSceneParameters.md), [SceneManager.CreateScene](SceneManagement.SceneManager.CreateScene.md), [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md) and [SceneManager.LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md).

### Properties

| Property | Description |
| --- | --- |
| [None](SceneManagement.LocalPhysicsMode.None.md) | No local 2D or 3D physics Scene will be created. |
| [Physics2D](SceneManagement.LocalPhysicsMode.Physics2D.md) | A local 2D physics Scene will be created and owned by the Scene. |
| [Physics3D](SceneManagement.LocalPhysicsMode.Physics3D.md) | A local 3D physics Scene will be created and owned by the Scene. |
