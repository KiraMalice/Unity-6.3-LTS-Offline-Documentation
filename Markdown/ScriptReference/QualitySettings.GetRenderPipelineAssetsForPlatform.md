---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.GetRenderPipelineAssetsForPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.GetRenderPipelineAssetsForPlatform.html"
source_sha256: 933632bc05d7ec0fa37dbdf894f05db0d1fc4b60d9a97b6f8d738a9a0eaaa9f1
---

# [QualitySettings](QualitySettings.md).GetRenderPipelineAssetsForPlatform

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static void GetRenderPipelineAssetsForPlatform(string buildTargetGroupName,
out HashSet<T> uniqueRenderPipelineAssets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTargetGroupName | The platform to obtain the Render Pipeline Assets. |
| uniqueRenderPipelineAssets | A collection with the non null selected Render Pipeline Assets for the platform. |

### Description

[Editor Only] Obtains a set with the non null Render Pipeline Assets selected on all the Quality Levels for the given platform.

---

## Declaration

```csharp
public static void GetRenderPipelineAssetsForPlatform(string buildTargetGroupName,
out HashSet<T> uniqueRenderPipelineAssets,
out bool allLevelsAreOverridden);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTargetGroupName | The platform to obtain the Render Pipeline Assets. |
| uniqueRenderPipelineAssets | A collection with the non null selected Render Pipeline Assets for the platform. |
| allLevelsAreOverridden | An additional information that state if all quality settings were overridden in the project. |

### Description

[Editor Only] Obtains a set with the non null Render Pipeline Assets selected on all the Quality Levels for the given platform.

```csharp
public T[] GetAllRenderPipelineAssets<T>(BuildTarget platform)
    where T : RenderPipelineAsset
{
    var activeBuildTargetGroup = BuildPipeline.GetBuildTargetGroup(platform);
    var namedBuildTarget = NamedBuildTarget.FromBuildTargetGroup(activeBuildTargetGroup);
    QualitySettings.GetRenderPipelineAssetsForPlatform<T>(namedBuildTarget.TargetName, out var uniqueAssets, out bool allLevelsAreOverridden);
    if(allLevelsAreOverridden)
        return uniqueAssets.ToArray();

    return Array.Empty<T>();
}
```
