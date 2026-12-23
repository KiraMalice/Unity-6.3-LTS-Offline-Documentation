---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetRangeLimits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetRangeLimits.html"
source_sha256: d35578b5bb8d0e6bda7ac130160019cb478e363bb3527755d49b3d45626c59eb
---

**Method group is Obsolete**

# [ShaderUtil](ShaderUtil.md).GetRangeLimits

## Declaration

```csharp
Obsolete 


public static float GetRangeLimits(Shader s,
int propertyIdx,
int defminmax);
```

### Parameters

| Parameter | Description |
| --- | --- |
| defminmax | Which value to get: 0 = default, 1 = min, 2 = max. |
| s | The shader to check against. |
| propertyIdx | The property index to use. |

### Description

Get Limits for a range property at index propertyIdx of Shader s.
