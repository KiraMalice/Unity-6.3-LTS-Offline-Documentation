---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-canSetTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-canSetTime.html"
source_sha256: 76d5d4b31426b2be706e1d9318e538d102fbbd7c7882114e92530586ff5b4a9d
---

# [VideoPlayer](Video.VideoPlayer.md).canSetTime

## Declaration

```csharp
public bool canSetTime;
```

### Description

Whether you can change the current time using the [VideoPlayer.time](Video.VideoPlayer-time.md) or [VideoPlayer.frame](Video.VideoPlayer-frame.md) properties. (Read Only)

Seeking is not supported in all contexts. For example, seeking in a HTTP live stream.  
  
This value is only valid after the movie has been prepared. See [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md).
