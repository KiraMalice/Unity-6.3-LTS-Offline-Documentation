---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AwaitableCompletionSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AwaitableCompletionSource.html"
source_sha256: 14543c6e551287be0c3c718fb16695a3fe0db9c48791e72d720a8f7f410cdb6d
---

# AwaitableCompletionSource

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
| [Awaitable](AwaitableCompletionSource.Awaitable.md) | Get the awaitable controlled by the completion source. |

### Public Methods

| Method | Description |
| --- | --- |
| [Reset](AwaitableCompletionSource.Reset.md) | Reset the completion source (this will set the Awaitable property to a new Awaitable object). |
| [SetCanceled](AwaitableCompletionSource.SetCanceled.md) | Raise cancellation. |
| [SetException](AwaitableCompletionSource.SetException.md) | Raise completion with an exception. |
| [SetResult](AwaitableCompletionSource.SetResult.md) | Raise completion. |
| [TrySetCanceled](AwaitableCompletionSource.TrySetCanceled.md) | Raise cancellation (returns false if the awaitable was already completed or canceled). |
| [TrySetException](AwaitableCompletionSource.TrySetException.md) | Raise completion with an exception. |
| [TrySetResult](AwaitableCompletionSource.TrySetResult.md) | Raise the awaitable completion. |
