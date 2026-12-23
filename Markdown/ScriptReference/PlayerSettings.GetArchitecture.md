---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetArchitecture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetArchitecture.html"
source_sha256: 89d45314eb676102f351dcc5977377c92512a8ccb5187f0876d5a0e9a0dfd325
---

# [PlayerSettings](PlayerSettings.md).GetArchitecture

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int GetArchitecture(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Returns

**int**
An integer value associated with the architecture of the build target. 0 - None, 1 - ARM64, 2 - Universal.

### Description

Gets the architecture for the given build target.

---

## Declaration

```csharp
Obsolete 


public static int GetArchitecture(BuildTargetGroup targetGroup);
```

### Description

BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
