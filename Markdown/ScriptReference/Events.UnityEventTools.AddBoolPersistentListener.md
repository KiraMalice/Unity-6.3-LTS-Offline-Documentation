---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventTools.AddBoolPersistentListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventTools.AddBoolPersistentListener.html"
source_sha256: b1bf10051470b495c8687aade398c14ed953d8b4cc4533914a9f6573406dfb51
---

# [UnityEventTools](Events.UnityEventTools.md).AddBoolPersistentListener

## Declaration

```csharp
public static void AddBoolPersistentListener(Events.UnityEventBase unityEvent,
UnityAction<bool> call,
bool argument);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unityEvent | Event to modify. |
| call | Function to call. |
| argument | Argument to use when invoking. |

### Description

Adds a persistent, preset call to the listener.
