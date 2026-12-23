---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-stiffnessFrequency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-stiffnessFrequency.html"
source_sha256: 169b6dcfa297fb0795a7fbbd94ee2d0fc3086620f6872f2f0582b44eac254945
---

# [Cloth](Cloth.md).stiffnessFrequency

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public float stiffnessFrequency;
```

### Description

Sets the stiffness frequency parameter.

The stiffness frequency controls the power-law nonlinearity of all rate of change parameters (stretch stiffness, shear stiffness, bending stiffness, tether stiffness, self-collision stiffness, motion constraint stiffness, damp coefficient, linear and angular drag coefficients). Increasing the frequency avoids numerical cancellation for values near zero or one, but increases the non-linearity of the parameter. It is not recommended to change this parameter after cloth initialization. For example, the portion of edge overstretch removed per second is equal to the stretch stiffness raised to the power of the stiffness frequency.
