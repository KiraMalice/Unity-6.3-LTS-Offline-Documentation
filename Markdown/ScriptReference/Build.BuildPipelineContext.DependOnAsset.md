---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.BuildPipelineContext.DependOnAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.BuildPipelineContext.DependOnAsset.html"
source_sha256: 89fecb1fc7586e42abae1e15eb2bd0ca83d92285772646be14828139a491cacf
---

# [BuildPipelineContext](Build.BuildPipelineContext.md).DependOnAsset

## Declaration

```csharp
public static void DependOnAsset(Object asset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| asset | The Unity Object from an asset. |

### Description

Allows you to specify that a Scene depends on contents of an asset directly provided.

Scene rebuild will be triggered if the condition is true:
\* if the asset or any of its dependencies changes.
