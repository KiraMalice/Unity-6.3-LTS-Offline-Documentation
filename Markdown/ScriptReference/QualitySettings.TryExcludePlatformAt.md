---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.TryExcludePlatformAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.TryExcludePlatformAt.html"
source_sha256: 68a34a39a87f77bea0073a9a76413a618aedb4d905251533a4cce2299b7f9df3
---

# [QualitySettings](QualitySettings.md).TryExcludePlatformAt

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static bool TryExcludePlatformAt(string buildTargetGroupName,
int index,
out Exception error);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTargetGroupName | The platform name. |
| index | The index of the Quality Level, must be positive and lower than the count of Quality Levels. |
| error | The error raised by the API. |

### Returns

**bool**
True if no errors were found.

### Description

[Editor Only] Excludes a platform for the given Quality Level.

```csharp
public void ExcludeQualityLevelForPlatform(int qualityLevelToExclude, BuildTarget platformToExclude)
{
    var activeBuildTargetGroup = BuildPipeline.GetBuildTargetGroup(platformToExclude);
    var namedBuildTarget = NamedBuildTarget.FromBuildTargetGroup(activeBuildTargetGroup);
    bool result = QualitySettings.TryExcludePlatformAt(namedBuildTarget.TargetName, qualityLevelToExclude, out var ex);
    Debug.Log(result
        ? "Successfully excluded the platform at the specified quality level."
        : $"Failed to exclude the platform. {ex.Message}");
}
```

Exclude a given platform in a given Quality Level index.
