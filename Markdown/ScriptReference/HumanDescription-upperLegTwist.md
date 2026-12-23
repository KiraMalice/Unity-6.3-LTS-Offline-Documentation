---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanDescription-upperLegTwist.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanDescription-upperLegTwist.html"
source_sha256: 729029e159ba095b7de3c51bc566fe30fcac2e6025865a83b0e2698ad8ea29d9
---

# [HumanDescription](HumanDescription.md).upperLegTwist

## Declaration

```csharp
public float upperLegTwist;
```

### Description

Defines how the upper leg's roll/twisting is distributed between the thigh and knee joints.

When the upper leg needs to twist or roll based on IK, `upperLegTwist` (a weighted range of 0..1) determines how much rotation is applied to the thigh and knee. When `upperLegTwist` is set to 0, the twist applies entirely to the thigh. When set to 1, the twist applies entirely to the knee. The default value of 0.5 evenly distributes the twist between both the thigh and the knee.  
  
Additional resources: [HumanDescription.lowerArmTwist](HumanDescription-lowerArmTwist.md), [HumanDescription.lowerLegTwist](HumanDescription-lowerLegTwist.md), [HumanDescription.upperArmTwist](HumanDescription-upperArmTwist.md).
