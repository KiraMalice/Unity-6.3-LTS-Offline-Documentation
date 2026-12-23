---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.CalculatePlayerDependenciesForGameManagers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.CalculatePlayerDependenciesForGameManagers.html"
source_sha256: b1a51956e9c2bdbbb3d3bc43025be06f85f82dde130e2e39decb6c74d1c76ef4
---

**Method group is Obsolete**

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).CalculatePlayerDependenciesForGameManagers

## Declaration

```csharp
Obsolete 


public static Build.Content.GameManagerDependencyInfo CalculatePlayerDependenciesForGameManagers(Build.Content.BuildSettings settings,
Build.Content.BuildUsageTagGlobal globalUsage,
Build.Content.BuildUsageTagSet usageSet);
```

## Declaration

```csharp
Obsolete 


public static Build.Content.GameManagerDependencyInfo CalculatePlayerDependenciesForGameManagers(Build.Content.BuildSettings settings,
Build.Content.BuildUsageTagGlobal globalUsage,
Build.Content.BuildUsageTagSet usageSet,
Build.Content.BuildUsageCache usageCache);
```

## Declaration

```csharp
Obsolete 


public static Build.Content.GameManagerDependencyInfo CalculatePlayerDependenciesForGameManagers(Build.Content.BuildSettings settings,
Build.Content.BuildUsageTagGlobal globalUsage,
Build.Content.BuildUsageTagSet usageSet,
Build.Content.BuildUsageCache usageCache,
Build.Content.DependencyType mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | Settings for dependency calculation. |
| globalUsage | Global usage tag for lighting and fog modes in use in the project. |
| usageSet | Output usage tags generated from dependency calculation. |
| usageCache | Optional cache object to use for improving performance with multiple calls to this api. |
| mode | Specifies how to calculate dependencies between internal Unity game managers and game assets. |

### Returns

**GameManagerDependencyInfo**
The calculated dependencies for internal Unity game manager classes.

### Description

Calculates dependency information for various internal Unity game manager classes.

Internal use only. See note on [ContentBuildInterface](Build.Content.ContentBuildInterface.md).
