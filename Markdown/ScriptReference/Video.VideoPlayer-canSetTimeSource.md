---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-canSetTimeSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-canSetTimeSource.html"
source_sha256: 7270b46b58f79ef0dbb0de52b054802cc18e60f32c24f932fabf6edc61be0df6
---

**Method group is Obsolete**

# [VideoPlayer](Video.VideoPlayer.md).canSetTimeSource

## Declaration

```csharp
Obsolete 

public bool canSetTimeSource;
```

### Description

[DEPRECATED] Whether you can change the time source followed by the [VideoPlayer](Video.VideoPlayer.md). (Read Only)

Certain playback engines can only follow their own internal clock.  
  
This value is only valid after the movie has been prepared. See [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md).
