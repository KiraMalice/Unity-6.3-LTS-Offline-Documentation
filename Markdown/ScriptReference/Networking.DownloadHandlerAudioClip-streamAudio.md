---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerAudioClip-streamAudio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerAudioClip-streamAudio.html"
source_sha256: 50e497d52878c855df1795eaffe76a163d7abf5d400ffd61c3790dd698d089fe
---

# [DownloadHandlerAudioClip](Networking.DownloadHandlerAudioClip.md).streamAudio

## Declaration

```csharp
public bool streamAudio;
```

### Description

Create streaming [AudioClip](AudioClip.md).

Creates an AudioClip that can begin playback without needing the whole file to be downloaded. After starting the download, you must perform checks to determine that enough of your file has downloaded before attempting playback. To do this, poll [UnityWebRequest.downloadedBytes](Networking.UnityWebRequest-downloadedBytes.md) to calculate an average download speed. Only begin playback after your checks confirm that the remainder of the file will finish downloading before the playback of your AudioClip finishes.  
  
*Note:* When streamAudio is true, it supersedes compression, and the download handler creates an AudioClip similar to an imported clip with the loadType [AudioClipLoadType.Streaming](AudioClipLoadType.Streaming.md).
