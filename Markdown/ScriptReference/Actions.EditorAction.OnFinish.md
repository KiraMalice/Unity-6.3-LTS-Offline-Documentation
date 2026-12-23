---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Actions.EditorAction.OnFinish.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Actions.EditorAction.OnFinish.html"
source_sha256: 699d892ca1615fc3aaed7e094b955d746dabaef6f8d5f2fe688d9a96e7f5ec02
---

# [EditorAction](Actions.EditorAction.md).OnFinish

## Declaration

```csharp
protected void OnFinish(Actions.EditorActionResult result);
```

### Parameters

| Parameter | Description |
| --- | --- |
| result | The state that the [EditorAction](Actions.EditorAction.md) was finished in. |

### Description

Callback raised when the [EditorAction](Actions.EditorAction.md) is finished.

This function is responsible for finalizing and cleaning up any state created by the [EditorAction](Actions.EditorAction.md).   
  
When the [EditorActionResult](Actions.EditorActionResult.md) is cancelled, remove any created artifacts from the scene. When the result is [EditorActionResult.Success](Actions.EditorActionResult.Success.md), clean up any temporary resources and commit the finalized objects to the scene.
