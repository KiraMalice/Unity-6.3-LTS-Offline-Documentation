---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-userData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-userData.html"
source_sha256: 7beb66d081ea44b5e439df369f1ba810c0719e7d774285cf1eec36fa4edae11f
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).userData

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsUserData userData;
```

### Description

Get/Set [PhysicsUserData](LowLevelPhysics2D.PhysicsUserData.md) that can be used for any purpose.
This cannot be set on the [PhysicsWorld.defaultWorld](LowLevelPhysics2D.PhysicsWorld-defaultWorld.md) and will always be at the default.
The physics system doesn't use this data, it is entirely for custom use.
