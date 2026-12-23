---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableOutputExtensions.PushNotification.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableOutputExtensions.PushNotification.html"
source_sha256: 05a627b6b2d16be675742deda006bb01ad0f6d1c4055888a967f143d757fcf39
---

# [PlayableOutputExtensions](Playables.PlayableOutputExtensions.md).PushNotification

## Declaration

```csharp
public static void PushNotification(U output,
Playables.Playable origin,
Playables.INotification notification,
object context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | The output sending the notification. |
| origin | The originating playable of the notification. |
| notification | The notification to be sent. |
| context | Extra information about the state when the notification was fired. |

### Description

Queues a notification to be sent through the Playable system.

```csharp
using UnityEngine;
using UnityEngine.Playables;
class ExamplePlayableBehaviour : PlayableBehaviour
{
    private static readonly Notification s_BlendNotification = new Notification("BlendComplete");
    private float m_lastWeight = 0;

    public override void PrepareFrame(Playable playable, FrameData info)
    {
        if (m_lastWeight < 1 && info.effectiveWeight == 1)
        {
            info.output.PushNotification(playable, s_BlendNotification, m_lastWeight);
        }
        m_lastWeight = info.effectiveWeight;
    }
}
```
