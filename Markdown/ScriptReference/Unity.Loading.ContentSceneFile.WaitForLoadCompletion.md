---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentSceneFile.WaitForLoadCompletion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentSceneFile.WaitForLoadCompletion.html"
source_sha256: a68a3021dbc032748d2092401eeeb89e463cddf43e01340c9e919d3266ef2ae5
---

# [ContentSceneFile](Unity.Loading.ContentSceneFile.md).WaitForLoadCompletion

## Declaration

```csharp
public bool WaitForLoadCompletion(int timeoutMs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| timeoutMs | The maximum time in milliseconds this function will wait before returning. Pass 0 to block indefinitely until completion. |

### Returns

**bool**
Returns false if the timeout was reached before ContentFile completed loading.

### Description

Blocks on the main thread until the load operation completes. This function can be slow and so should be used carefully to avoid frame rate stuttering.
