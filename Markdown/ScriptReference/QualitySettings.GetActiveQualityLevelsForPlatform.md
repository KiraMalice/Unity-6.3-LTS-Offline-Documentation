---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.GetActiveQualityLevelsForPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.GetActiveQualityLevelsForPlatform.html"
source_sha256: 5dc85c9cdbaddc8a8a7780d96948fe864e84c547cb4229cffe467f357404c4a1
---

# [QualitySettings](QualitySettings.md).GetActiveQualityLevelsForPlatform

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static int[] GetActiveQualityLevelsForPlatform(string buildTargetGroupName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTargetGroupName | The platform target. |

### Returns

**int[]**
The array with the Quality Level indexes that are selected for the given platform.

### Description

[Editor Only] Obtains an array with the Quality Level indexes that are selected for the given platform.

```csharp
public int[] GetActiveQualityLevelsForPlatform(BuildTarget platform)
{
    var activeBuildTargetGroup = BuildPipeline.GetBuildTargetGroup(platform);
    var namedBuildTarget = NamedBuildTarget.FromBuildTargetGroup(activeBuildTargetGroup);
    return QualitySettings.GetActiveQualityLevelsForPlatform(namedBuildTarget.TargetName);
}
```

Obtains the indexes that where a given platform is included.
