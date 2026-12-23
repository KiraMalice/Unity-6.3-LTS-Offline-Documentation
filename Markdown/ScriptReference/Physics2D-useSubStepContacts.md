---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-useSubStepContacts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-useSubStepContacts.html"
source_sha256: a6af718530641e7ee92cb3a1fab84ed844e3fa02e9c818ad3bf2a1c728a9bf73
---

# [Physics2D](Physics2D.md).useSubStepContacts

## Declaration

```csharp
public static bool useSubStepContacts;
```

### Description

Whether to calculate contacts for all simulation sub-steps or only the first sub-step.

When simulation sub-stepping is enabled with [Physics2D.useSubStepping](Physics2D-useSubStepping.md), this property is used to control the whether or not contacts are calculated for all sub-steps or only the first sub-step.  
  
When enabled, contacts are calculated for all sub-steps. This provides a more accurate simulation for each sub-step but will reduce performance. In most cases, this extra contact calculation isn't required.  
  
When disabled, contacts are only calculated for the first sub-step. Subsequent sub-steps only perform integration and constraint solving. This increases performance whilst still maintaining a stable simulation. In most cases, this should be used.  
  
Additional resources: [Physics2D.useSubStepping](Physics2D-useSubStepping.md), [Physics2D.minSubStepFPS](Physics2D-minSubStepFPS.md), [Physics2D.maxSubStepCount](Physics2D-maxSubStepCount.md), [PhysicsScene2D.subStepCount](PhysicsScene2D-subStepCount.md) and [PhysicsScene2D.subStepLostTime](PhysicsScene2D-subStepLostTime.md).
