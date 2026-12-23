---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-aabbMargin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-aabbMargin.html"
source_sha256: 45716bbd3d813752b5dd19ddd5963057540536da938ee96e9e211fe4c7b8af08
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).aabbMargin

## Declaration

```csharp
public static float aabbMargin;
```

### Description

The distance used to expand AABBs in the broadphase dynamic tree, in meters. This allows broadphase proxies to move by a small amount without triggering a tree adjustment.
This value is 0.05f \* [PhysicsWorld.lengthUnitsPerMeter](LowLevelPhysics2D.PhysicsWorld-lengthUnitsPerMeter.md). Normally this is 5cm.
