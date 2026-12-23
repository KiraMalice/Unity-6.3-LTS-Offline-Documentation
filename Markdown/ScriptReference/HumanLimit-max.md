---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanLimit-max.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanLimit-max.html"
source_sha256: 0502815d9ee17509e1d3a2969503b4aef7279a9a9f465cc046f52c7c5226669b
---

# [HumanLimit](HumanLimit.md).max

## Declaration

```csharp
public Vector3 max;
```

### Description

The maximum rotation away from the initial value that this muscle can apply.

The [center](HumanLimit-center.md) property specifies the rotation of the bone when the muscle is at "rest". The `max` value specfies the maximum rotation in degrees away from the rest value that the muscle can apply. The [min](HumanLimit-min.md) value specifies a similar limit but in the negative direction of rotation.  
  
The allowed range for the maximum is 0..180 degrees.  
  
Additional resources: [HumanLimit.useDefaultValues](HumanLimit-useDefaultValues.md).
