---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-canSetTimeUpdateMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-canSetTimeUpdateMode.html"
source_sha256: 0572e859dc80ff2d3555264c15aefb4ce4a9864d82f2599a4083828bd317f418
---

# [VideoPlayer](Video.VideoPlayer.md).canSetTimeUpdateMode

## Declaration

```csharp
public bool canSetTimeUpdateMode;
```

### Description

Whether you can change the time source followed by the [VideoPlayer](Video.VideoPlayer.md). (Read Only)

Certain playback engines can only follow their own internal clock.  
  
This value is only valid after the movie has been prepared. See [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md).
