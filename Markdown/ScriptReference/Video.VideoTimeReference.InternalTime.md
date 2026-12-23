---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoTimeReference.InternalTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoTimeReference.InternalTime.html"
source_sha256: 7b9ee389ccba3b8f02376fa44c83e05cb3b5a1fa9542c17e55fef803d70a56fe
---

# [VideoTimeReference](Video.VideoTimeReference.md).InternalTime

## Declaration

```csharp

```

### Description

The internal reference clock the [VideoPlayer](Video.VideoPlayer.md) observes to detect and correct drift.

The VideoPlayer relies on its own internal clock to manage the timing and playback of the video. Unity uses [Time.realtimeSinceStartup](Time-realtimeSinceStartup.md) as a point of reference to detect and correct any drift during playback.  
  
This timing is separate from Unity’s global time or any system time references. This means that if you pause or change the application's [Time.timeScale](Time-timeScale.md), the video will continue to play as normal.
