---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene2D.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene2D.IsValid.html"
source_sha256: caa768cb91fece97395661104a9f44436c5c11851d6222ed1c67845ae8fdcc41
---

# [PhysicsScene2D](PhysicsScene2D.md).IsValid

## Declaration

```csharp
public bool IsValid();
```

### Returns

**bool**
True when the physics Scene valid.

### Description

Determines whether the physics Scene is valid or not.

If the physics Scene is associated with a specific [Scene](SceneManagement.Scene.md) which has been destroyed then the physics Scene is no longer valid. Note that the [Physics2D.defaultPhysicsScene](Physics2D-defaultPhysicsScene.md) is always valid.
