---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventTools.RegisterBoolPersistentListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventTools.RegisterBoolPersistentListener.html"
source_sha256: 17c78fdac7882b6dce4b22e7a17be7bd6f2bb10a57f4d80b39eca580b53bfb32
---

# [UnityEventTools](Events.UnityEventTools.md).RegisterBoolPersistentListener

## Declaration

```csharp
public static void RegisterBoolPersistentListener(Events.UnityEventBase unityEvent,
int index,
UnityAction<bool> call,
bool argument);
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
