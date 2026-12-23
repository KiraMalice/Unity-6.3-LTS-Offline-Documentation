---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventTools.RegisterIntPersistentListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventTools.RegisterIntPersistentListener.html"
source_sha256: 73f81203e09a654f8d2272fafd4e0d5e61f8e9c6d3752df9cb93fe03bb8aead1
---

# [UnityEventTools](Events.UnityEventTools.md).RegisterIntPersistentListener

## Declaration

```csharp
public static void RegisterIntPersistentListener(Events.UnityEventBase unityEvent,
int index,
UnityAction<int> call,
int argument);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unityEvent | Event to modify. |
| index | Index to modify. |
| call | Function to call. |
| argument | Argument to use when invoking. |

### Description

Modifies the event at the given index.
