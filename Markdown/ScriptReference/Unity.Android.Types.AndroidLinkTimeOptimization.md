---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Types.AndroidLinkTimeOptimization.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Types.AndroidLinkTimeOptimization.html"
source_sha256: 2037d5d16cf9d0a45378fdf35803af523bdadcdbb6ff808853637326b019b304
---

# AndroidLinkTimeOptimization

enumeration

## Declaration

```csharp

```

### Description

Specifies the available options for the Unity engine code to use in non-development builds. Only supported on Meta Quest.

You can set the value of this enum to [linkTimeOptimization](Android.UserBuildSettings-linkTimeOptimization.md) property. For more information, refer to [Link Time Optimization](https://llvm.org/docs/LinkTimeOptimization.html).

### Properties

| Property | Description |
| --- | --- |
| [None](Unity.Android.Types.AndroidLinkTimeOptimization.None.md) | The project build uses the default Unity engine code. |
| [Thin](Unity.Android.Types.AndroidLinkTimeOptimization.Thin.md) | The project build uses precompiled and thin link time optimized (ThinLTO) Unity engine code. |
