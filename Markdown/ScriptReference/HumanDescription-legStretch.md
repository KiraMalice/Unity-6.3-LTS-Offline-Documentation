---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanDescription-legStretch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanDescription-legStretch.html"
source_sha256: a75d563d747c304fde3c7f0a17ec401e5108bed4980b8e448e252b7061a14930
---

# [HumanDescription](HumanDescription.md).legStretch

## Declaration

```csharp
public float legStretch;
```

### Description

Amount by which the leg's length is allowed to stretch when using IK.

Inverse Kinematics (IK) can often be handled more smoothly if a small amount of "slack" is allowed in the positions of bones relative to each other. This property controls how much slack is available in the leg joints.  
  
The value is given in world distance units in the range 0..1. For example, with the default setting of 0.05, the leg will begin to stretch when the IK goal is at 95% of the target and will stretch by 5%. The stretch is carried out by translating both the knee and ankle transforms.  
  
The ideal value will depend on the rig and the animation but in general, a larger value will make for a smoother IK computation at the expense of more unrealistic stretching of the leg.  
  
Additional resources: [HumanDescription.armStretch](HumanDescription-armStretch.md).
