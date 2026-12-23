---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.Dispatcher.Enqueue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.Dispatcher.Enqueue.html"
source_sha256: 43f88f8edb79924eb24a2acc09efde18c4bc7bc628fda8895673820888ee5a63
---

# [Dispatcher](Search.Dispatcher.md).Enqueue

## Declaration

```csharp
public static void Enqueue(Unity.Android.Gradle.Manifest.Action action);
```

## Declaration

```csharp
public static void Enqueue(Unity.Android.Gradle.Manifest.Action action,
double delayInSeconds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| action | Action to be executed in the main thread later. |
| delay | Minimum amount of time in seconds for which the main thread will wait before executing the enqueued action. |

### Description

This function can be used in a thread to enqueue an action that will be executed later in the main thread.
