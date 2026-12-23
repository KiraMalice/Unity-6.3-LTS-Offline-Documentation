---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene.IsValid.html"
source_sha256: 6f5bc4b11b4c08cc46f1fd7a9706736618d24cdbf0055448ad659c2331c8eb43
---

# [PhysicsScene](PhysicsScene.md).IsValid

## Declaration

```csharp
public bool IsValid();
```

### Returns

**bool**
Is the physics scene valid?

### Description

Gets whether the physics Scene is valid or not.

If the physics Scene is associated with a specific [Scene](SceneManagement.Scene.md) which has been destroyed then the physics Scene is no longer valid. Note that the [Physics.defaultPhysicsScene](Physics-defaultPhysicsScene.md) is always valid.
