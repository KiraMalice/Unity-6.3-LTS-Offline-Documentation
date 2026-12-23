---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildMarkup-ignoreFromBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildMarkup-ignoreFromBuild.html"
source_sha256: baccdcc079e6dbb51bab4754234346205b3dc3d72d7ebe9f9910efe51a87c140
---

# [NavMeshBuildMarkup](AI.NavMeshBuildMarkup.md).ignoreFromBuild

## Declaration

```csharp
public bool ignoreFromBuild;
```

### Description

Use this to specify whether the GameObject and its children should be ignored.

If you set this to `true`, the GameObject and its children will not be included as part of the NavMesh.  
  
 Set [overrideIgnore](AI.NavMeshBuildMarkup-overrideIgnore.md) to `true` in order for this property to have the intended effect. When `overrideIgnore` is `false` this property inherits the value from the markup of a parent object, if that exists, otherwise it is set to `false`.
