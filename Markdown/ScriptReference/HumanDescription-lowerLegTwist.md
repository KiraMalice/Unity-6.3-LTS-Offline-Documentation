---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanDescription-lowerLegTwist.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanDescription-lowerLegTwist.html"
source_sha256: 1b70df44063e8089e5e2c28da5080936b3259ecb2383df15a3af64dc851116b0
---

# [HumanDescription](HumanDescription.md).lowerLegTwist

## Declaration

```csharp
public float lowerLegTwist;
```

### Description

Defines how the lower leg's roll/twisting is distributed between the knee and ankle.

When the lower leg needs to twist or roll based on IK, `lowerLegTwist` (a weighted range of 0..1) determines how much rotation is applied to the knee and ankle. When `lowerLegTwist` is set to 0, the twist applies entirely to the knee. When set to 1, the twist applies entirely to the ankle. The default value of 0.5 evenly distributes the twist between both the knee and the ankle.  
  
Additional resources: [HumanDescription.upperArmTwist](HumanDescription-upperArmTwist.md), [HumanDescription.lowerArmTwist](HumanDescription-lowerArmTwist.md), [HumanDescription.upperLegTwist](HumanDescription-upperLegTwist.md).
