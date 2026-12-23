---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPipeline.GetBuildTargetName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPipeline.GetBuildTargetName.html"
source_sha256: 5c55e9b2817397cbac11c84031fb12f57e03036a570012618928cd4eabed55a6
---

# [BuildPipeline](BuildPipeline.md).GetBuildTargetName

## Declaration

```csharp
public static string GetBuildTargetName(BuildTarget targetPlatform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetPlatform | An instance of the [BuildTarget](BuildTarget.md) enum. |

### Returns

**string**
Target platform name represented by the passed in [BuildTarget](BuildTarget.md).

### Description

Given a BuildTarget will return the well known string representation for the build target platform.
