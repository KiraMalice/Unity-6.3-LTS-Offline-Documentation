---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentFile.WaitForCompletion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentFile.WaitForCompletion.html"
source_sha256: 0c33e3c6546e0f62ff3f8ecef0aba2156a0bf22f8f4d933628ee6ed968cd6146
---

# [ContentFile](Unity.Loading.ContentFile.md).WaitForCompletion

## Declaration

```csharp
public bool WaitForCompletion(int timeoutMs);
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
