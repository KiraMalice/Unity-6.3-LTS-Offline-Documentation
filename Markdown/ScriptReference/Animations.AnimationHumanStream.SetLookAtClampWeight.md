---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationHumanStream.SetLookAtClampWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationHumanStream.SetLookAtClampWeight.html"
source_sha256: 0b659603c3f60badc4745428cb157581c3a6497a53924c7cf549273812cdf99a
---

# [AnimationHumanStream](Animations.AnimationHumanStream.md).SetLookAtClampWeight

## Declaration

```csharp
public void SetLookAtClampWeight(float weight);
```

### Parameters

| Parameter | Description |
| --- | --- |
| weight | The LookAt clamp weight. |

### Description

Sets the LookAt clamp weight.

0.0 means the character is unrestrained in motion. 1.0 means the character is clamped (look at becomes impossible). 0.5 means the character is able to move on half of the possible range (180 degrees).  
  
Additional resources: [SolveIK](Animations.AnimationHumanStream.SolveIK.md), [SetLookAtPosition](Animations.AnimationHumanStream.SetLookAtPosition.md).
