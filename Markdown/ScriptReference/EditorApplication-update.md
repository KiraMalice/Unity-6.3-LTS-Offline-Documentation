---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-update.html"
source_sha256: 12851f2c8c54a4eb5cbddb5bb3e5c0de64e97b2362fbd07a558fcfdc1e019200
---

# [EditorApplication](EditorApplication.md).update

## Declaration

```csharp
public static EditorApplication.CallbackFunction update;
```

### Description

Delegate called periodically at the editor's tick rate for performing checks or updates.

`EditorApplication.update` is not tied to the update loop of your project in Play mode. Instead, this callback follows the Editor's tick rate. The Editor's tick rate is not fixed and it can vary in different situations. Under normal circumstances, the Editor tries to respect the integer `ApplicationIdleTime` stored in [EditorPrefs](EditorPrefs.md) for the interval between ticks, with a default value of 4ms. However, running in the background, running in headless mode, or performing a drag operation can affect the tick rate.
Additional resources: [EditorApplication.delayCall](EditorApplication-delayCall.md)
