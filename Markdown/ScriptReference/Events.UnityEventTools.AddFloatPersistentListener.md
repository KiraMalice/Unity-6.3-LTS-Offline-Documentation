---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventTools.AddFloatPersistentListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventTools.AddFloatPersistentListener.html"
source_sha256: 4b80a7286612342562c7423e3d9fde5342290585c0bdb5506b8b5a7de7d76ea2
---

# [UnityEventTools](Events.UnityEventTools.md).AddFloatPersistentListener

## Declaration

```csharp
public static void AddFloatPersistentListener(Events.UnityEventBase unityEvent,
UnityAction<float> call,
float argument);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unityEvent | Event to modify. |
| call | Function to call. |
| argument | Argument to use when invoking. |

### Description

Adds a persistent, preset call to the listener.
