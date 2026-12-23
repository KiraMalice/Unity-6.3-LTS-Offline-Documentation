---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Awaitable.EndOfFrameAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Awaitable.EndOfFrameAsync.html"
source_sha256: 946f927293e0c3cee3709e51a77707a20fa193cbd7676da97f43afd64ceab739
---

# [Awaitable](Awaitable.md).EndOfFrameAsync

## Declaration

```csharp
public static Awaitable EndOfFrameAsync(CancellationToken cancellationToken);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cancellationToken | Optional cancellation token used to signal cancellation. |

### Description

Resumes execution after all Unity subsystems have run for the current frame.

**Note:** This method can only be called from the main thread and always completes on main thread.
Also, in Editor, this awaitable is incompatible with BatchMode and requires the game to be in play mode (in edit mode, it will never complete).

```csharp
private async Awaitable DoSomethingAsync()
{
   Debug.Log("Before game systems got updated for current thread");
   await Awaitable.EndOfFrameAsync();
   Debug.Log("After game systems got updated for current thread");
}
```
