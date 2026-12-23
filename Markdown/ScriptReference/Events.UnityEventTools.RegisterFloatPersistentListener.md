---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventTools.RegisterFloatPersistentListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventTools.RegisterFloatPersistentListener.html"
source_sha256: 07c11c6ec1d311096c545e5a1e7022ce2a2a2d4790ca9e898b124d04c3a6e837
---

# [UnityEventTools](Events.UnityEventTools.md).RegisterFloatPersistentListener

## Declaration

```csharp
public static void RegisterFloatPersistentListener(Events.UnityEventBase unityEvent,
int index,
UnityAction<float> call,
float argument);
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
