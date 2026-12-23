---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.IsPlatformIncluded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.IsPlatformIncluded.html"
source_sha256: b745bef9333c0e3a0b71ae9ffee6fb06f9eeaf74316152a7db8f6522808df610
---

# [QualitySettings](QualitySettings.md).IsPlatformIncluded

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static bool IsPlatformIncluded(string buildTargetGroupName,
int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTargetGroupName | The platform name. |
| index | The index of the Quality Level, must be positive and lower than the count of Quality Levels. |

### Returns

**bool**
If the platform is included.

### Description

[Editor Only] Returns if the given platform is included by the Quality Level.

```csharp
    public bool IsPlatformIcluded(BuildTarget platform, int index)
    {
        var activeBuildTargetGroup = BuildPipeline.GetBuildTargetGroup(platform);
        var namedBuildTarget = NamedBuildTarget.FromBuildTargetGroup(activeBuildTargetGroup);
        return QualitySettings.IsPlatformIncluded(namedBuildTarget.TargetName, index);
    }
```
