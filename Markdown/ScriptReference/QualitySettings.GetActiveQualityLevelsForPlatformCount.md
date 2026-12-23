---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.GetActiveQualityLevelsForPlatformCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.GetActiveQualityLevelsForPlatformCount.html"
source_sha256: c1cca6e0c70d240dae6d8c343c9af1c673addddc2f60dfcba6ecf5b159c0da87
---

# [QualitySettings](QualitySettings.md).GetActiveQualityLevelsForPlatformCount

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static int GetActiveQualityLevelsForPlatformCount(string buildTargetGroupName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTargetGroupName | The platform to obtain the number of selected Quality Levels. |

### Returns

**int**
The total amount of Quality Levels active for the given platform.

### Description

[Editor Only] Obtains the number of Quality Levels that are selected for a given platform.

```csharp
public int GetActiveActiveQualityLevelsForPlatform(BuildTarget platform)
{
    var activeBuildTargetGroup = BuildPipeline.GetBuildTargetGroup(platform);
    var namedBuildTarget = NamedBuildTarget.FromBuildTargetGroup(activeBuildTargetGroup);
    return QualitySettings.GetActiveQualityLevelsForPlatformCount(namedBuildTarget.TargetName);
}
```

Returns the count of quality levels that are including the given platform.
