---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanLimit-min.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanLimit-min.html"
source_sha256: d87127cfb4bd7d3a155a9d550a1a24a0465ee57e979a79c140a481e0a676b512
---

# [HumanLimit](HumanLimit.md).min

## Declaration

```csharp
public Vector3 min;
```

### Description

The maximum negative rotation away from the initial value that this muscle can apply.

The [center](HumanLimit-center.md) property specifies the rotation of the bone when the muscle is at "rest". The `min` value specfies the maximum negative rotation in degrees away from the rest value that the muscle can apply. The [max](HumanLimit-max.md) value specifies a similar limit but in the positive direction of rotation.  
  
The allowed range for the minimum is -180..0 degrees.  
  
Additional resources: [HumanLimit.useDefaultValues](HumanLimit-useDefaultValues.md).
