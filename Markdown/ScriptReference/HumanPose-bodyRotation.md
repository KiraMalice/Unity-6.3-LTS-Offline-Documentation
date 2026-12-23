---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanPose-bodyRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanPose-bodyRotation.html"
source_sha256: 4622326f8d8012261481bb6b6f2ae1aae10b5fb2bfdba6279386efa28b26821e
---

# [HumanPose](HumanPose.md).bodyRotation

## Declaration

```csharp
public Quaternion bodyRotation;
```

### Description

The human body orientation for that pose.

Average body orientation. The average body orientation up vector is computed out of the hips and shoulders middle points. The front vector is then the cross product of the up vector and average left/right hips/shoulders vectors.
