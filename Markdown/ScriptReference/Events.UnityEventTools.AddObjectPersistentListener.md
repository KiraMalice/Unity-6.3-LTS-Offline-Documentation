---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventTools.AddObjectPersistentListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventTools.AddObjectPersistentListener.html"
source_sha256: db41eae31b4a7f636f0f95f672cab7f485d9450989ef7859bece499980099f28
---

# [UnityEventTools](Events.UnityEventTools.md).AddObjectPersistentListener

## Declaration

```csharp
public static void AddObjectPersistentListener(Events.UnityEventBase unityEvent,
UnityAction<T> call,
T argument);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unityEvent | Event to modify. |
| call | Function to call. |
| argument | Argument to use when invoking. |

### Description

Adds a persistent, preset call to the listener.
