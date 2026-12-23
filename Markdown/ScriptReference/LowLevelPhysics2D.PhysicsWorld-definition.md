---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-definition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-definition.html"
source_sha256: fa63c7e5f793898a309620bc4011c0fd25538e12e1655c759e307528475e41a1
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).definition

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsWorldDefinition definition;
```

### Description

Get/Set a world definition by accessing all of its current properties.
This is provided as convenience only and should not be used when performance is important as all the properties defined in the definition are accessed sequentially.
You should try to only use the specific properties you need rather than using this feature.
