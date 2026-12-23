---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Awaitable.BackgroundThreadAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Awaitable.BackgroundThreadAsync.html"
source_sha256: 3af2dda1a5525c236634e3d1d2bab52db212f19a7df2b949678e46cb1afb3cca
---

# [Awaitable](Awaitable.md).BackgroundThreadAsync

## Declaration

```csharp
public static BackgroundThreadAwaitable BackgroundThreadAsync();
```

### Returns

**BackgroundThreadAwaitable**
Awaitable object that completes when switching to a background thread.

### Description

Resumes execution on a ThreadPool background thread. Completes immediately when called from a background thread.

```csharp
public async Awaitable Start()
{
    await Awaitable.BackgroundThreadAsync();
    // do some heavy math here without blocking the frame
    float result = 42;
    //switch back to the main frame to be able to call SceneManager.LoadSceneAsync
    await Awaitable.MainThreadAsync();
    await SceneManager.LoadSceneAsync("my-scene");
}
```
