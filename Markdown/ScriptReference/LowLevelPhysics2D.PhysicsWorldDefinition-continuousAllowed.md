---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-continuousAllowed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-continuousAllowed.html"
source_sha256: 8b19115f860c789f462a826d1704c302d47ed38e3a8cff24c0c7c5bd123587c1
---

# [PhysicsWorldDefinition](LowLevelPhysics2D.PhysicsWorldDefinition.md).continuousAllowed

## Declaration

```csharp
public bool continuousAllowed;
```

### Description

Controls if continuous collision detection will be used between Dynamic and Static bodies.
Generally you should keep continuous collision enabled to prevent fast moving objects from going through Static objects.
The performance gain from disabling continuous collision is minor.
See [PhysicsWorld.continuousAllowed](LowLevelPhysics2D.PhysicsWorld-continuousAllowed.md)
