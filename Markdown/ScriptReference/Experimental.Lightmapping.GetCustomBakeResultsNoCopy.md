---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Lightmapping.GetCustomBakeResultsNoCopy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Lightmapping.GetCustomBakeResultsNoCopy.html"
source_sha256: 4603ba2e538c944e653ba5c5e1dcda0417b2a99f6d1ea2cbffcc0a88a933a172
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Lightmapping](Experimental.Lightmapping.md).GetCustomBakeResultsNoCopy

## Declaration

```csharp
Obsolete 


public static ReadOnlySpan<Vector4> GetCustomBakeResultsNoCopy();
```

### Returns

**ReadOnlySpan<Vector4>**
The unnormalized amount of sky visibility for the input points (in xyz). The w component is the fraction of rays that strike backfaces.

### Description

Retrieve the custom bake results.

The custom bake calculates the amount of sky visible from the input sample points. The value is computed by shooting rays on the upper hemisphere above each point and the result is the fraction of samples that reach the sky in a direct line from each position (accounting for transparency). Each ray is offset by the value specified in the w component of the input. The result value is a single floating point number and is stored in (xyz) and will be unnormalized. The value can be normalized by dividing with the number of samples used for the custom bake. The w component of the result represent the fraction of samples that strike a backface and can be used to detect samples that lie inside geometry (i.e. they will have a high w value).
The data can be used in a custom shader to account for sky visibility on objects that are difficult to bake such as trees and foliage. This way points that lie within the crown of a tree for example will become darker since fewer rays will escape to the sky.
