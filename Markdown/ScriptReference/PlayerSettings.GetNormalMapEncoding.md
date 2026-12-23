---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetNormalMapEncoding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetNormalMapEncoding.html"
source_sha256: 5f94c872d52ffcd9622063bf497e78b098f220af87ca71cacb52b90d5a33e3a4
---

# [PlayerSettings](PlayerSettings.md).GetNormalMapEncoding

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static NormalMapEncoding GetNormalMapEncoding(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Description

Gets the [NormalMapEncoding](NormalMapEncoding.md) for the build target you select.

---

## Declaration

```csharp
Obsolete 


public static NormalMapEncoding GetNormalMapEncoding(BuildTargetGroup platform);
```

### Description

BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
