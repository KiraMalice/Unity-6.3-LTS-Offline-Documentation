---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelCollider.GetGroundHit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelCollider.GetGroundHit.html"
source_sha256: 8f1d171304aa38876ba6c6d4f75d1e3366f0b44e42a116057d1fcb6d7a56fd4d
---

# [WheelCollider](WheelCollider.md).GetGroundHit

[Switch to Manual](../Manual/class-WheelCollider.md "Go to WheelCollider Component in the Manual")

## Declaration

```csharp
public bool GetGroundHit(out WheelHit hit);
```

### Description

Gets ground collision data for the wheel.

If the wheel collides with something, returns `true` and fills the `hit` structure. If the wheel
is not colliding, returns `false` and leaves `hit` structure unchanged.  
  
The reported hit is always the closest one. Because the tire friction model does not automatically
respond to other [PhysicsMaterial](PhysicsMaterial.md)s, any simulation of different ground materials must be done
manually by adjusting [forwardFriction](WheelCollider-forwardFriction.md) and [sidewaysFriction](WheelCollider-sidewaysFriction.md) based on collider's
material returned here.
