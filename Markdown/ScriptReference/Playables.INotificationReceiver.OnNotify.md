---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.INotificationReceiver.OnNotify.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.INotificationReceiver.OnNotify.html"
source_sha256: 5d6ac53be198c35ca3e8108eebffe8093cb3ec4a8c8e3fa70826d4382ff38aca
---

# [INotificationReceiver](Playables.INotificationReceiver.md).OnNotify

## Declaration

```csharp
public void OnNotify(Playables.Playable origin,
Playables.INotification notification,
object context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The playable that sent the notification. |
| notification | The received notification. |
| context | User defined data that depends on the type of notification. Uses this to pass necessary information that can change with each invocation. |

### Description

The method called when a notification is raised.

[PlayableOutputExtensions.PushNotification](Playables.PlayableOutputExtensions.PushNotification.md) contains an example on how to send a notification.

```csharp
using UnityEngine;
using UnityEngine.Playables;
class NotificationLogger : MonoBehaviour, INotificationReceiver
{
    public void OnNotify(Playable origin, INotification notification, object context)
    {
        Debug.Log(notification.id);
    }
}
```
