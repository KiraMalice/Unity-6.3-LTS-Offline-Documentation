---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody-definition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody-definition.html"
source_sha256: 70f6f46bf74e316875595d015c9f22106122f11efd2bb62d1c59351adbcea729
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).definition

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsBodyDefinition definition;
```

### Description

Get/Set a body definition by accessing all of its current properties.
This is provided as convenience only and should not be used when performance is important as all the properties defined in the definition are accessed sequentially.
You should try to only use the specific properties you need rather than using this feature.
