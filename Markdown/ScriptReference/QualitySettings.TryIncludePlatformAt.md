---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.TryIncludePlatformAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.TryIncludePlatformAt.html"
source_sha256: 808ecd2515fe1b8eda504a0124cdc4cf2765e3d3f122a70d86b9277a652cfcf2
---

# [QualitySettings](QualitySettings.md).TryIncludePlatformAt

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static bool TryIncludePlatformAt(string buildTargetGroupName,
int index,
out Exception error);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTargetGroupName | The platform name. |
| index | The index of the Quality Level, must be positive and lower than the count of Quality Levels. |
| error | The error found by the API. |

### Returns

**bool**
If errors were found.

### Description

[Editor Only] Includes a platform to be supported by the Quality Level.

```csharp
public void IncludeQualityLevelForPlatform(int qualityLevelToExclude, BuildTarget platformToExclude)
{
    var activeBuildTargetGroup = BuildPipeline.GetBuildTargetGroup(platformToExclude);
    var namedBuildTarget = NamedBuildTarget.FromBuildTargetGroup(activeBuildTargetGroup);
    bool result = QualitySettings.TryIncludePlatformAt(namedBuildTarget.TargetName, qualityLevelToExclude, out var ex);
    Debug.Log(result
        ? "Successfully included the platform at the specified quality level."
        : $"Failed to include the platform. {ex.Message}");
}
```

Includes a platform in a given Quality Level.
