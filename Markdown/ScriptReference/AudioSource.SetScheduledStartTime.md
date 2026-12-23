---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.SetScheduledStartTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.SetScheduledStartTime.html"
source_sha256: ec295b7d939fe0ca8b1fce3e46a1e84125f124a937f34a123a176bccdcd1319b
---

# [AudioSource](AudioSource.md).SetScheduledStartTime

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public void SetScheduledStartTime(double time);
```

### Parameters

| Parameter | Description |
| --- | --- |
| time | Time in seconds. |

### Description

Changes the time at which a sound that has already been scheduled to play will start.

Notice that depending on the timing not all rescheduling requests can be fulfilled.  
  
One interesting use case for this is stinger sound effects that are initiated by game events, but that you also want to be synchronized to specific beats in music. Then this function can be used to defer the stinger until the next musical transition.  
  
**Note:** In general it is better to use [PlayScheduled](AudioSource.PlayScheduled.md) to cue up audio. Only use SetScheduledStartTime if you have scheduled an audio clip to play in the future and you need to change the time at which it starts. Calling SetScheduledStartTime will not cause an un-scheduled audio clip to play.  
  
Additional resources: [PlayScheduled](AudioSource.PlayScheduled.md).
