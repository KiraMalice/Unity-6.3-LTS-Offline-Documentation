---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventTools.RegisterObjectPersistentListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventTools.RegisterObjectPersistentListener.html"
source_sha256: 52841ce953706a0c7d162d76c18a5b5f029dc42318e73b0322e053b47e57cb4a
---

# [UnityEventTools](Events.UnityEventTools.md).RegisterObjectPersistentListener

## Declaration

```csharp
public static void RegisterObjectPersistentListener(Events.UnityEventBase unityEvent,
int index,
UnityAction<T> call,
T argument);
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
