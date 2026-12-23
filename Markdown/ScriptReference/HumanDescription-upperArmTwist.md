---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanDescription-upperArmTwist.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanDescription-upperArmTwist.html"
source_sha256: 96e2782091cc2616727d58576ede78ca289440b55a77ed6b6dd1601aeed78249
---

# [HumanDescription](HumanDescription.md).upperArmTwist

## Declaration

```csharp
public float upperArmTwist;
```

### Description

Defines how the upper arm's roll/twisting is distributed between the shoulder and elbow joints.

When the upper arm needs to twist or roll based on IK, `upperArmTwist` (a weighted range of 0..1) determines how much rotation is applied to the shoulder and elbow. When `upperArmTwist` is set to 0, the twist applies entirely to the shoulder. When set to 1, the twist applies entirely to the elbow. The default value of 0.5 evenly distributes the twist between both the shoulder and the elbow.  
  
Additional resources: [HumanDescription.lowerArmTwist](HumanDescription-lowerArmTwist.md), [HumanDescription.lowerLegTwist](HumanDescription-lowerLegTwist.md), [HumanDescription.upperLegTwist](HumanDescription-upperLegTwist.md).
