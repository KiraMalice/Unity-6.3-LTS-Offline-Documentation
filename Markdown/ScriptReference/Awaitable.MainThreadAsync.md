---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Awaitable.MainThreadAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Awaitable.MainThreadAsync.html"
source_sha256: 4bc911c8005c6f0eb2308c588187e25fde003576bff98891821576fcbd68bfd7
---

# [Awaitable](Awaitable.md).MainThreadAsync

## Declaration

```csharp
public static MainThreadAwaitable MainThreadAsync();
```

### Returns

**MainThreadAwaitable**
Awaitable object that completes when switching to the main thread.

### Description

Resumes execution on the Unity main thread. Completes immediately when called from the main thread.

```csharp
public async Awaitable Start()
{
    await Awaitable.BackgroundThreadAsync();
    // do some heavy math here without blocking the frame
    float result = 42;
    // switch back to the main frame to be able to call SceneManager.LoadSceneAsync
    await Awaitable.MainThreadAsync();
    await SceneManager.LoadSceneAsync("my-scene");
}
```
