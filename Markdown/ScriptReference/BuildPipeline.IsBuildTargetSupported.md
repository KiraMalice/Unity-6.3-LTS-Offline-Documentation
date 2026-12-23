---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPipeline.IsBuildTargetSupported.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPipeline.IsBuildTargetSupported.html"
source_sha256: f05f1a89a537a60d7500c5c69c91dea9f0ee0cbe94834baad10d9bd296cf5cd0
---

# [BuildPipeline](BuildPipeline.md).IsBuildTargetSupported

## Declaration

```csharp
public static bool IsBuildTargetSupported(BuildTargetGroup buildTargetGroup,
BuildTarget target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTargetGroup | build target group |
| target | build target |

### Description

Returns true if the specified build target is currently available in the Editor.
