---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelCollider-motorTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelCollider-motorTorque.html"
source_sha256: ac1677f32063773d915bde0e6b72ef1477e29d662b9b986e66f73116db8ca97c
---

# [WheelCollider](WheelCollider.md).motorTorque

[Switch to Manual](../Manual/class-WheelCollider.md "Go to WheelCollider Component in the Manual")

## Declaration

```csharp
public float motorTorque;
```

### Description

Motor torque on the wheel axle expressed in Newton metres. Positive or negative depending on direction.

To simulate brakes, do not use negative motor torque - use [brakeTorque](WheelCollider-brakeTorque.md) instead.
