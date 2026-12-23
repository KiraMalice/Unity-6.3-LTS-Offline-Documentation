---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/JointLimits-contactDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/JointLimits-contactDistance.html"
source_sha256: 671ea8f5e0a92e7c6452a8800b52d6093f72c72fddbdc9c1874a03ad74b93cdb
---

# [JointLimits](JointLimits.md).contactDistance

## Declaration

```csharp
public float contactDistance;
```

### Description

Distance inside the limit value at which the limit will be considered to be active by the solver.

Setting this low can cause jittering, but runs fast. Setting high can deduce jittering, but runs the solver more often. **(0 = use defaults)**
  
For translational joints the unit is meters.
  
For rotational joints the unit is degrees.
  
Pipeline:
![](../../StaticFiles/ScriptRefImages/Physics_ContactDistancePipeline.png).
