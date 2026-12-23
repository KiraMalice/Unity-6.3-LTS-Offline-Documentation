---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableOutputExtensions.GetNotificationReceivers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableOutputExtensions.GetNotificationReceivers.html"
source_sha256: 4292a0d3de4b0102083a98fcc3ce42483a22bb619d9bd55a626b3211004ae70e
---

# [PlayableOutputExtensions](Playables.PlayableOutputExtensions.md).GetNotificationReceivers

## Declaration

```csharp
public static INotificationReceiver[] GetNotificationReceivers(U output);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | The output holding the receivers. |

### Returns

**INotificationReceiver[]**
Returns the list of registered receivers.

### Description

Retrieves the list of notification receivers currently registered on the output.
