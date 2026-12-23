---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.GetPostprocessOrder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.GetPostprocessOrder.html"
source_sha256: 5675313c047a209988b8766f708a9c8d6052a90fd903251647a58259f8f18887
---

# [AssetPostprocessor](AssetPostprocessor.md).GetPostprocessOrder

## Declaration

```csharp
public int GetPostprocessOrder();
```

### Description

Returns the execution order priority for this asset postprocessor.

Override this method to control the execution order of multiple asset postprocessors. Return an integer value where lower values are processed first.  
  
The default implementation returns 0. Postprocessors with negative values run before the default, and positive values run after.  
  
This method doesn't affect the execution order of AssetPostprocessorOnPostprocessAllAssets callbacks, which use dependency attributes instead.
