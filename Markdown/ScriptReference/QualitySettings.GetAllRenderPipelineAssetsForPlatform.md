---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.GetAllRenderPipelineAssetsForPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.GetAllRenderPipelineAssetsForPlatform.html"
source_sha256: cc0e5902e17da846a5742d7d756fce8aa8c20ebcef77d6035b9446d31e481906
---

# [QualitySettings](QualitySettings.md).GetAllRenderPipelineAssetsForPlatform

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static void GetAllRenderPipelineAssetsForPlatform(string buildTargetGroupName,
ref List<RenderPipelineAsset> renderPipelineAssets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTargetGroupName | The platform to obtain the Render Pipeline Assets. |
| renderPipelineAssets | The list that will be filled with the unfiltered Render Pipeline Assets. There might be null Render Pipeline Assets. |

### Description

[Editor Only] Fills the given list with all the Render Pipeline Assets on any Quality Level for the given platform. Without filtering by Render Pipeline Asset type or null.

```csharp
public RenderPipelineAsset[] GetAllRenderPipelineAssets(BuildTarget platform)
{
    var activeBuildTargetGroup = BuildPipeline.GetBuildTargetGroup(platform);
    var namedBuildTarget = NamedBuildTarget.FromBuildTargetGroup(activeBuildTargetGroup);
    List<RenderPipelineAsset> assets = new List<RenderPipelineAsset>();
    QualitySettings.GetAllRenderPipelineAssetsForPlatform(namedBuildTarget.TargetName, ref assets);
    return assets.ToArray();
}
```

Gets all the Render Pipeline Assets. That are included in all the Quality levels for the given platform.
