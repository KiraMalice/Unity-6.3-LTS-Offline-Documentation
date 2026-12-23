---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanDescription-armStretch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanDescription-armStretch.html"
source_sha256: 6fa2a823be3de8a15fe705e2e6a7b99935317b3f5a50087ea30c319418f30d17
---

# [HumanDescription](HumanDescription.md).armStretch

## Declaration

```csharp
public float armStretch;
```

### Description

Amount by which the arm's length is allowed to stretch when using IK.

Inverse Kinematics (IK) can often be handled more smoothly if a small amount of "slack" is allowed in the positions of bones relative to each other. This property controls how much slack is available in the arm joints.  
  
The value is given in world distance units in the range 0..1. For example, with the default setting of 0.05, the arm will begin to stretch when the IK goal is at 95% of the target and will stretch by 5%. The stretch is carried out by translating both the elbow and wrist transforms.  
  
The ideal value will depend on the rig and the animation but in general, a larger value will make for a smoother IK computation at the expense of more unrealistic stretching of the arm.  
  
Additional resources: [HumanDescription.legStretch](HumanDescription-legStretch.md).
