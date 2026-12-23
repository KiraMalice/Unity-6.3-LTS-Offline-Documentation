---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.BuildPipelineContext.DependOnPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.BuildPipelineContext.DependOnPath.html"
source_sha256: 722680b14724bc87330e8e72f08ff7fd6dc77fa83c46a516477b76a4895ba197
---

# [BuildPipelineContext](Build.BuildPipelineContext.md).DependOnPath

## Declaration

```csharp
public static void DependOnPath(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path of the dependency. |

### Description

Allows you to specify that a Scene depends on contents of a source asset at the provided path.

Scene rebuild will be triggered if either of the conditions are true:
\* The asset at the path changes
\* The asset at the path moves.
