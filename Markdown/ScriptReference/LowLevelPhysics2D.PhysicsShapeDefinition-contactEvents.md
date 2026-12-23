---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-contactEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-contactEvents.html"
source_sha256: 6dda4a55c60bfdd07db2dc618ebcad33cbb8ae209581741616eeea9cee634b7a
---

# [PhysicsShapeDefinition](LowLevelPhysics2D.PhysicsShapeDefinition.md).contactEvents

## Declaration

```csharp
public bool contactEvents;
```

### Description

Controls whether this shape produces contact events which can be retrieved after the simulation has completed.
This only applies to kinematic and dynamic bodies.
A contact event is produced if either shapes involved have their contactEvents enabled.
Changing this at run-time may lead to lost begin/end events.
