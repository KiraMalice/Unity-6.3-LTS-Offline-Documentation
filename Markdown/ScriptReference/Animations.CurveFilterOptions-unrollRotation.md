---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.CurveFilterOptions-unrollRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.CurveFilterOptions-unrollRotation.html"
source_sha256: dd3478ad0a3e167ef44943d0a695dfaefa6aebbcb81e680928577c950aab8039
---

# [CurveFilterOptions](Animations.CurveFilterOptions.md).unrollRotation

## Declaration

```csharp
public bool unrollRotation;
```

### Description

Whether to apply rotation unrolling. This option is enabled by default.

Enable this option to unroll rotation curves. This results in rotation curves with keys set to all values rather than being set between -180 and 180 degrees. Unrolling rotation curves may apply keyframe reduction. Use [CurveFilterOptions.floatError](Animations.CurveFilterOptions-floatError.md) to set the keyframe reduction tolerance. Note that the unroll filter is applied to curves with the bindings localEulerAngles, localEulerAnglesBaked and localEulerAnglesRaw bound to transforms. The unroll filter is only applied to rotations with curves present on all three axes (x, y, and z).
