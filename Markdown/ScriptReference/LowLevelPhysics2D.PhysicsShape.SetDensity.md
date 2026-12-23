---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.SetDensity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.SetDensity.html"
source_sha256: 130dd96c3b24b8d9f170c6d66d2f258281f5138605257259ad6dd47d9633d600
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).SetDensity

## Declaration

```csharp
public void SetDensity(float density,
bool updateBodyMass);
```

### Parameters

| Parameter | Description |
| --- | --- |
| density | The density to set. |
| updateBodyMass | Whether to update the body mass configuration. Not doing so is faster, especially when setting multiple shapes. |

### Description

Set the shape density.
See [PhysicsBody.massConfiguration](LowLevelPhysics2D.PhysicsBody-massConfiguration.md).
