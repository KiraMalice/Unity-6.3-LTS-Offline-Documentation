---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanLimit-center.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanLimit-center.html"
source_sha256: 90131cd1cec89b8d61a3d4460b5bb9b8361e15d8896d3864fa8640743e9407c2
---

# [HumanLimit](HumanLimit.md).center

## Declaration

```csharp
public Vector3 center;
```

### Description

The default orientation of a bone when no muscle action is applied.

The vector value represents the bone's rotation in degrees around the X, Y and Z axes relative to the initial position of the bone in the skeleton. Any muscle rotation subsequently applied to the bone will be relative to this value.  
  
If [useDefaultValues](HumanLimit-useDefaultValues.md) is enabled, the value of `center` will be [0, 0, 0].  
  
Additional resources: [HumanLimit.useDefaultValues](HumanLimit-useDefaultValues.md).
