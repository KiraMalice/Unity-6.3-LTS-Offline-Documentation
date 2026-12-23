---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint2D-connectedBody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint2D-connectedBody.html"
source_sha256: 09b4ac67e38085e9a21ce42c322792d9de8f14b706e2654e52c2ce53999c6e50
---

# [Joint2D](Joint2D.md).connectedBody

## Declaration

```csharp
public Rigidbody2D connectedBody;
```

### Description

The Rigidbody2D object to which the other end of the joint is attached (ie, the object without the joint component).

If this property is set to null then the joint attaches to a fixed point in space rather than another Rigidbody2D.  
  
Unity does not support connecting a joint to a [Rigidbody2D](Rigidbody2D.md) in a different [Scene](SceneManagement.Scene.md) that is using a local physics Scene. If a joint is connected to a [Rigidbody2D](Rigidbody2D.md), and then that [Rigidbody2D](Rigidbody2D.md) is moved to a [Scene](SceneManagement.Scene.md) that uses [LocalPhysicsMode.Physics2D](SceneManagement.LocalPhysicsMode.Physics2D.md), then the joint is automatically disconnected from the [Rigidbody2D](Rigidbody2D.md).  
  
Additional resources: [Scene](SceneManagement.Scene.md), [LocalPhysicsMode](SceneManagement.LocalPhysicsMode.md), [Rigidbody2D](Rigidbody2D.md) and [collideConnected](Joint2D-collideConnected.md).
