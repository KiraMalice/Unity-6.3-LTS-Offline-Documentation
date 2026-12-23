---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.CalculatePlayerDependenciesForScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.CalculatePlayerDependenciesForScene.html"
source_sha256: c2c58f0eacb5733c60bfc77a502fedc1d0feba7278be3497b5f18900c2e3bffc
---

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).CalculatePlayerDependenciesForScene

## Declaration

```csharp
public static Build.Content.SceneDependencyInfo CalculatePlayerDependenciesForScene(string scenePath,
Build.Content.BuildSettings settings,
Build.Content.BuildUsageTagSet usageSet);
```

## Declaration

```csharp
public static Build.Content.SceneDependencyInfo CalculatePlayerDependenciesForScene(string scenePath,
Build.Content.BuildSettings settings,
Build.Content.BuildUsageTagSet usageSet,
Build.Content.BuildUsageCache usageCache);
```

### Parameters

| Parameter | Description |
| --- | --- |
| usageCache | Optional cache object to use for improving performance with multiple calls to this api. |
| scenePath | Input path of the Scene for dependency calculation. |
| settings | Settings for dependency calculation. |
| usageSet | Output usage tags generated from dependency calculation. |

### Returns

**SceneDependencyInfo**
Dependency information for the Scene.

### Description

Calculates the Scene dependency information.

Internal use only. See note on [ContentBuildInterface](Build.Content.ContentBuildInterface.md).
