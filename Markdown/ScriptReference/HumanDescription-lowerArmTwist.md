---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanDescription-lowerArmTwist.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanDescription-lowerArmTwist.html"
source_sha256: 79eeb6c4bc8051e8415d0d9d46103a42c55295619cd67cf18ef07f458dd9ee20
---

# [HumanDescription](HumanDescription.md).lowerArmTwist

## Declaration

```csharp
public float lowerArmTwist;
```

### Description

Defines how the lower arm's roll/twisting is distributed between the elbow and wrist joints.

When the lower arm needs to twist or roll based on IK, `lowerArmTwist` (a weighted range of 0..1) determines how much rotation is applied to the wrist and elbow. When `lowerArmTwist` is set to 0, the twist applies entirely to the elbow. When set to 1, the twist applies entirely to the wrist. The default value of 0.5 evenly distributes the twist between both the elbow and the wrist.  
  
Additional resources: [HumanDescription.upperArmTwist](HumanDescription-upperArmTwist.md), [HumanDescription.lowerLegTwist](HumanDescription-lowerLegTwist.md), [HumanDescription.upperLegTwist](HumanDescription-upperLegTwist.md).
