---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint-connectedBody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint-connectedBody.html"
source_sha256: 7923ae16810d0510f483c2c251f68cda9db29111fa6b8c4b73e49697ce3cf4b6
---

# [Joint](Joint.md).connectedBody

## Declaration

```csharp
public Rigidbody connectedBody;
```

### Description

A reference to another rigidbody this joint connects to.

If not set then the joint connects the object to a fixed point in world space.  
  
Unity does not support connecting a joint to a [Rigidbody](Rigidbody.md) in a different [Scene](SceneManagement.Scene.md) that is using a local physics Scene. If a joint is connected to a [Rigidbody](Rigidbody.md), and then that [Rigidbody](Rigidbody.md) is moved to a [Scene](SceneManagement.Scene.md) that uses [LocalPhysicsMode.Physics3D](SceneManagement.LocalPhysicsMode.Physics3D.md), then the joint is automatically disconnected from the [Rigidbody](Rigidbody.md).  
  
Additional resources: [Scene](SceneManagement.Scene.md) and [LocalPhysicsMode](SceneManagement.LocalPhysicsMode.md).
