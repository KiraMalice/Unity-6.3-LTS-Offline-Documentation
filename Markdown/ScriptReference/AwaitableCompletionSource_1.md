---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AwaitableCompletionSource_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AwaitableCompletionSource_1.html"
source_sha256: c203716c96f8be6a3c00c851c40a6892a33d8427a8576b916fd851a60dcab4cb
---

# AwaitableCompletionSource<T0>

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Objects allowing to control completion of an Awaitable object from user code.

### Properties

| Property | Description |
| --- | --- |
| [Awaitable](AwaitableCompletionSource_1.Awaitable.md) | Get the awaitable controlled by the completion source. |

### Public Methods

| Method | Description |
| --- | --- |
| [Reset](AwaitableCompletionSource_1.Reset.md) | Reset the completion source (this will set the Awaitable property to a new Awaitable object). |
| [SetCanceled](AwaitableCompletionSource_1.SetCanceled.md) | Raise cancellation. |
| [SetException](AwaitableCompletionSource_1.SetException.md) | Raise completion with an exception. |
| [SetResult](AwaitableCompletionSource_1.SetResult.md) | Raise completion. |
| [TrySetCanceled](AwaitableCompletionSource_1.TrySetCanceled.md) | Raise cancellation (returns false if the awaitable was already completed or canceled). |
| [TrySetException](AwaitableCompletionSource_1.TrySetException.md) | Raise completion with an exception. |
| [TrySetResult](AwaitableCompletionSource_1.TrySetResult.md) | Raise the awaitable completion. |
