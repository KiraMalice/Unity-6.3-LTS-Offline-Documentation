---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.OverrideMaximumHeightError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.OverrideMaximumHeightError.html"
source_sha256: 5683e9f4b1d9903636d6cbb4d35b0e248de2e66f974cfb9eca5a294b9e03f75d
---

# [TerrainData](TerrainData.md).OverrideMaximumHeightError

## Declaration

```csharp
public void OverrideMaximumHeightError(float[] maxError);
```

### Parameters

| Parameter | Description |
| --- | --- |
| maxError | Provided maximum height error values. |

### Description

Override the maximum tessellation height error with user provided values. Note that the overriden values get reset when the terrain resolution is changed and stays unchanged when the terrain heightmap is painted or changed via script.
