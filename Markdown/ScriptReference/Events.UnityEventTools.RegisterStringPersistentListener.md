---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventTools.RegisterStringPersistentListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventTools.RegisterStringPersistentListener.html"
source_sha256: 35b72605ddaa74a9ddbdff8f6c12a68d153b164e716e2fcf7ce8d5f9cf3f2446
---

# [UnityEventTools](Events.UnityEventTools.md).RegisterStringPersistentListener

## Declaration

```csharp
public static void RegisterStringPersistentListener(Events.UnityEventBase unityEvent,
int index,
UnityAction<string> call,
string argument);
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
