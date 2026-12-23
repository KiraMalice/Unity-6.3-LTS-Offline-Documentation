---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentFileUnloadHandle.WaitForCompletion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentFileUnloadHandle.WaitForCompletion.html"
source_sha256: b10e9f8c3957682781a74569f3d5db53cf5cce7ce2822cb17f004e58c742c931
---

# [ContentFileUnloadHandle](Unity.Loading.ContentFileUnloadHandle.md).WaitForCompletion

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

Blocks on the main thread until the unload operation completes. This function can be slow and so should be used carefully to avoid frame rate stuttering.
