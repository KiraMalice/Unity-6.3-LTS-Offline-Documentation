---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-triggerEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-triggerEvents.html"
source_sha256: f924ff254235d6b0118a658ed3ab73db5384d46828b6000a9d8b38533d320460
---

# [PhysicsShapeDefinition](LowLevelPhysics2D.PhysicsShapeDefinition.md).triggerEvents

## Declaration

```csharp
public bool triggerEvents;
```

### Description

Controls whether this shape produces trigger events which can be retrieved after the simulation has completed.
A trigger event is only produced if both shapes involved have their triggerEvents enabled.
This applies to triggers and non-triggers alike.
