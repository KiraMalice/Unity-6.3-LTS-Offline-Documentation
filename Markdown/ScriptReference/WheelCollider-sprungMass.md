---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelCollider-sprungMass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelCollider-sprungMass.html"
source_sha256: d5c8d07a5ae8c0b9a0443f5dc88a33273fdf7fa6b448f501f1e6c400f167976b
---

# [WheelCollider](WheelCollider.md).sprungMass

[Switch to Manual](../Manual/class-WheelCollider.md "Go to WheelCollider Component in the Manual")

## Declaration

```csharp
public float sprungMass;
```

### Description

The mass supported by this WheelCollider.

Vehicle simulation uses the sprung mass model that assumes each wheel supports a particular portion of the vehicle's total mass at rest. By default, the sprung mass distribution is computed automatically based on the positions of the wheels relative to the vehicle's center of mass. However, it's also possible to set the masses explicitly. In this case, the whole vehicle is marked as having an explicit mass distribution and no sprung masses will ever be computed for it until the explicit flag is reset by calling [WheelCollider.ResetSprungMasses](WheelCollider.ResetSprungMasses.md). Note that the sum of all the sprung masses should be equivalent to the total mass of the vehicle. Because of that, adjusting a wheel's sprung mass will naturally require updating the sprung masses for the other wheels of the vehicle in order to match the vehicle's mass.
