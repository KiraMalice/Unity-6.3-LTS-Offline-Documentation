---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SoftJointLimit-contactDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SoftJointLimit-contactDistance.html"
source_sha256: ddd25e2fe0eb12f55a0234d77d94e00fd0349ef12380f3ef6495717b705dc320
---

# [SoftJointLimit](SoftJointLimit.md).contactDistance

## Declaration

```csharp
public float contactDistance;
```

### Description

Determines how far ahead in space the solver can "see" the joint limit.

Distance inside the limit value at which the limit will be considered to be active by the solver.
  
For translational joints the unit is meters.
  
For rotational joints the unit is degrees.
  
Setting this low can cause jittering, but might run faster.
  
Setting this high can reduce jittering, but might run slower. Jointed objects will still fall asleep correctly.
  
**0 = use defaults**  
  
  
Pipeline:
![](../../StaticFiles/ScriptRefImages/Physics_ContactDistancePipeline.png).
