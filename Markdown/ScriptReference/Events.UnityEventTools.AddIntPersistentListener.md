---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventTools.AddIntPersistentListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventTools.AddIntPersistentListener.html"
source_sha256: cd72e372afcb862beec69083537a7547bbec6081ab85e8b10439ab1adfcecc0b
---

# [UnityEventTools](Events.UnityEventTools.md).AddIntPersistentListener

## Declaration

```csharp
public static void AddIntPersistentListener(Events.UnityEventBase unityEvent,
UnityAction<int> call,
int argument);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unityEvent | Event to modify. |
| call | Function to call. |
| argument | Argument to use when invoking. |

### Description

Adds a persistent, preset call to the listener.
