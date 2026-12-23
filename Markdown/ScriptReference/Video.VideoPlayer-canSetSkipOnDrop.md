---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-canSetSkipOnDrop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-canSetSkipOnDrop.html"
source_sha256: c37de16a7eb5a8932c67d824e170d6894e889894a19341d57c35d633e792d773
---

# [VideoPlayer](Video.VideoPlayer.md).canSetSkipOnDrop

## Declaration

```csharp
public bool canSetSkipOnDrop;
```

### Description

Whether frame-skipping to maintain synchronization can be controlled. (Read Only)

When `true`, the value of [VideoPlayer.skipOnDrop](Video.VideoPlayer-skipOnDrop.md) can be changed. When `false`, the value cannot be changed. This value is only valid after the movie has been prepared. See [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md).
