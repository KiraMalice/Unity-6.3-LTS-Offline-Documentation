---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Awaitable.FromAsyncOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Awaitable.FromAsyncOperation.html"
source_sha256: f25d3efdbc49aa0616057e102badd3876f0d9f4ff45e72060559579705442955
---

# [Awaitable](Awaitable.md).FromAsyncOperation

## Declaration

```csharp
public static Awaitable FromAsyncOperation(AsyncOperation op,
CancellationToken cancellationToken);
```

### Parameters

| Parameter | Description |
| --- | --- |
| op | Async operation object. |
| cancellationToken | Optional cancellation token. |

### Description

Creates an Awaitable from an existing [AsyncOperation](AsyncOperation.md) object.
