---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.Dispatcher.CallDelayed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.Dispatcher.CallDelayed.html"
source_sha256: 11dc334c7cf50db66932c3b29a1064908274e01e6f8ed4e5f270925e7fa7f479
---

# [Dispatcher](Search.Dispatcher.md).CallDelayed

## Declaration

```csharp
public static Unity.Android.Gradle.Manifest.Action CallDelayed(EditorApplication.CallbackFunction callback,
double seconds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | Callback to be executed later in the main thread. |
| seconds | Number of seconds to wait until the main thread executes the user callback. |

### Returns

**Action**
Returns an off handler that can be used to unregister the callback before it gets executed in the main thread later.

### Description

Register a callback to be executed later in the main thread.
