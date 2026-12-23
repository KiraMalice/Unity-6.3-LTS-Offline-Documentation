---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.SpringDamper.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.SpringDamper.html"
source_sha256: 6c96f2b25503c35394931f901054d1bf6604bc5b58822dc0723e29e2ed69260a
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).SpringDamper

## Declaration

```csharp
public static float SpringDamper(float frequency,
float damping,
float translation,
float speed,
float deltaTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| frequency | The frequency of the spring, in cycles per second. |
| damping | The damping of the spring. Must be >= zero. |
| translation | The current translation of the spring. |
| speed | The current speed of the spring. |
| deltaTime | The time over which to simulate the spring. |

### Returns

**float**
The new calculated spring speed.

### Description

Calculate a one-dimensional mass-spring-damper simulation which drives towards a zero translation.
You can then compute the new position using: "translation += newSpeed \* deltaTime;"
