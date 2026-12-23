---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Awaitable.Cancel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Awaitable.Cancel.html"
source_sha256: 04b7cda93c74df15d50a50f10a077a2d7b4f334e6465f2a6d2c278229543dc21
---

# [Awaitable](Awaitable.md).Cancel

## Declaration

```csharp
public void Cancel();
```

### Description

Cancels the awaitable. If the awaitable is being awaited, the awaiter receives a System.OperationCanceledException.

**Note:** Some methods returning an `Awaitable` also accept a `CancellationToken`, such as [Awaitable.WaitForSecondsAsync](Awaitable.WaitForSecondsAsync.md) and [Awaitable.NextFrameAsync](Awaitable.NextFrameAsync.md). For such methods, both cancellation models are equivalent: whether you call `Awaitable.Cancel` directly or trigger the supplied `CancellationToken`, the awaiter receives an `OperationCanceledException`.
