---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildMarkup-overrideIgnore.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildMarkup-overrideIgnore.html"
source_sha256: 2e02255c8ac917e1b2c12ce5aa5d7a5986e504a7daa680f2252d4f37d9a3260c
---

# [NavMeshBuildMarkup](AI.NavMeshBuildMarkup.md).overrideIgnore

## Declaration

```csharp
public bool overrideIgnore;
```

### Description

Set this to `true` in order to enable the [ignoreFromBuild](AI.NavMeshBuildMarkup-ignoreFromBuild.md) property.

In the case when a `NavMeshBuildMarkup` is used to change only the area type of an object, `overrideIgnore` should be set to `false` so that the `ignoreFromBuild` property will not have any effect.  
  
 If none of the objects in a hierarchy are marked with `ignoreFromBuild` set to `true` then no objects in that hierarchy will be ignored while building the NavMesh.
