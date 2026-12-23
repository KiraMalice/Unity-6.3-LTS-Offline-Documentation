---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-speculativeContactDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-speculativeContactDistance.html"
source_sha256: 0e709899a79ffe3063be6b32f3e809ad683c58f234865ef6f1693405327bc99d
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).speculativeContactDistance

## Declaration

```csharp
public static float speculativeContactDistance;
```

### Description

The distance at which speculative contacts will be calculated. This reduces jitter.
This value is 4.0f \* [PhysicsWorld.lengthUnitsPerMeter](LowLevelPhysics2D.PhysicsWorld-lengthUnitsPerMeter.md). Normally this is 2cm.
