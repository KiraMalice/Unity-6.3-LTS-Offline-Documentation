---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-dilatedRange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-dilatedRange.html"
source_sha256: e6e0ce66ea6683c503b955e8610620676028b4a5967f39b61e32b6bc1aafd278
---

# [Light](Light.md).dilatedRange

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public float dilatedRange;
```

### Description

The maximum distance the emitted light might travel from the position of the light. This property does not apply to directional lights.

The intensity might fall off to zero before the light reaches this distance.  
  
For non-area lights, the [Light.dilatedRange](Light-dilatedRange.md) property and the [Light.range](Light-range.md) property return the same value. For area lights, [Light.dilatedRange](Light-dilatedRange.md) is larger than [Light.range](Light-range.md) as it takes the size of the area light into account.
