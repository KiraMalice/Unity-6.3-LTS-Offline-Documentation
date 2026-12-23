---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Awaitable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Awaitable.html"
source_sha256: 3904fe6c051b194e20378b31c47199cb488d830d5d65c737936afd9005c9a86f
---

# Awaitable

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Custom Unity type that can be awaited and used as an async return type in the C# asynchronous programming model.

`Awaitable` is usually a preferable alternative to .NET `Task` for asynchronous code in Unity. It's important, however, to know the differences between the two. Most notably, instances of the `Awaitable` class are pooled and therefore not safe to `await` multiple times in the same method.  
  
For more information, refer to [Asynchronous programming with the Awaitable class](../Manual/async-await-support.md) in the Manual.

```csharp
private async Awaitable DoSomethingAsync()
{
   await LoadSceneAsync("SomeScene");
   await SomeApiReturningATask();
   await Awaitable.NextFrameAsync();
   // <...>
}
```

### Properties

| Property | Description |
| --- | --- |
| [IsCompleted](Awaitable.IsCompleted.md) | Indicates if the awaitable has run to completion. |

### Public Methods

| Method | Description |
| --- | --- |
| [Cancel](Awaitable.Cancel.md) | Cancels the awaitable. If the awaitable is being awaited, the awaiter receives a System.OperationCanceledException. |

### Static Methods

| Method | Description |
| --- | --- |
| [BackgroundThreadAsync](Awaitable.BackgroundThreadAsync.md) | Resumes execution on a ThreadPool background thread. Completes immediately when called from a background thread. |
| [EndOfFrameAsync](Awaitable.EndOfFrameAsync.md) | Resumes execution after all Unity subsystems have run for the current frame. |
| [FixedUpdateAsync](Awaitable.FixedUpdateAsync.md) | Resumes execution on the next fixed update frame. |
| [FromAsyncOperation](Awaitable.FromAsyncOperation.md) | Creates an Awaitable from an existing AsyncOperation object. |
| [MainThreadAsync](Awaitable.MainThreadAsync.md) | Resumes execution on the Unity main thread. Completes immediately when called from the main thread. |
| [NextFrameAsync](Awaitable.NextFrameAsync.md) | Resumes execution on the next frame. |
| [WaitForSecondsAsync](Awaitable.WaitForSecondsAsync.md) | Resumes execution after the specified number of seconds. |
