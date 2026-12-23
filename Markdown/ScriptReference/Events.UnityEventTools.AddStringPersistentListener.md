---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventTools.AddStringPersistentListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventTools.AddStringPersistentListener.html"
source_sha256: 96dc699146485b297051aaca8bd6e6d04506dc5812efe052615e26b84dcf7502
---

# [UnityEventTools](Events.UnityEventTools.md).AddStringPersistentListener

## Declaration

```csharp
public static void AddStringPersistentListener(Events.UnityEventBase unityEvent,
UnityAction<string> call,
string argument);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unityEvent | Event to modify. |
| call | Function to call. |
| argument | Argument to use when invoking. |

### Description

Adds a persistent, preset call to the listener.
