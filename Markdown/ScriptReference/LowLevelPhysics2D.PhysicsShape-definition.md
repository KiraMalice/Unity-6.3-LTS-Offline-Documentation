---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-definition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-definition.html"
source_sha256: 84156ab59ef2ae35b73295a926a0ddfe45f8ef38c0b91b95d87c5c2f45cff999
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).definition

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShapeDefinition definition;
```

### Description

Get/Set a shape definition by accessing all of its current properties.
This is provided as convenience only and should not be used when performance is important as all the properties defined in the definition are accessed sequentially.
You should try to only use the specific properties you need rather than using this feature.
