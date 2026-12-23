---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.SetLODSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.SetLODSettings.html"
source_sha256: eecd3890535474ce8fdddc36bcfedfa6d0aed8bd7bd0190ebbfab7e32f0e5d0b
---

# [QualitySettings](QualitySettings.md).SetLODSettings

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static void SetLODSettings(float lodBias,
int maximumLODLevel,
bool setDirty);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lodBias | Global multiplier for the LOD's switching distance. |
| maximumLODLevel | A maximum LOD level. All LOD groups. |
| setDirty | If true, marks all views as dirty. |

### Description

Sets the [lodBias](QualitySettings-lodBias.md) and [maximumLODLevel](QualitySettings-maximumLODLevel.md) at the same time.

If you pass in `true` for the `setDirty` parameter, Unity refreshes all views.  
  
Additional resources: [lodBias](QualitySettings-lodBias.md), [maximumLODLevel](QualitySettings-maximumLODLevel.md).
