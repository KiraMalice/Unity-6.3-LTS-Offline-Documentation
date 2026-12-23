---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelCollider.ResetSprungMasses.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelCollider.ResetSprungMasses.html"
source_sha256: 8bccacc4521a7a560973fe265114abd8a03c52bac38808a0a96898c742820d35
---

# [WheelCollider](WheelCollider.md).ResetSprungMasses

[Switch to Manual](../Manual/class-WheelCollider.md "Go to WheelCollider Component in the Manual")

## Declaration

```csharp
public void ResetSprungMasses();
```

### Description

Reset the sprung masses of the vehicle.

Recomputes the sprung masses of all wheels of the vehicle this wheel belongs to. In addition, it clears the internal explicit sprung mass distribution flag if that was raised before by calling [WheelCollider.sprungMass](WheelCollider-sprungMass.md). Note that because this function works with the vehicle itself but not just one wheel, it's enough to call it once for a vehicle, invoked with any wheel.
