---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerAudioClip-audioClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerAudioClip-audioClip.html"
source_sha256: d41100aa6756b2e16a45599c3d71029e7eebd38d051551323cd04ffd1d887ce5
---

# [DownloadHandlerAudioClip](Networking.DownloadHandlerAudioClip.md).audioClip

## Declaration

```csharp
public AudioClip audioClip;
```

### Description

Returns the downloaded [AudioClip](AudioClip.md), or `null`. (Read Only)

This property returns an [AudioClip](AudioClip.md) object. If Unity was unable to decode the downloaded data, or has not yet finished decompressing/decoding the downloaded data, this property will return `null`.  
  
If all data has not yet been downloaded, accessing this property will throw an [InvalidOperationException](http://msdn.microsoft.com/en-us/library/system.invalidoperationexception).  
  
*Note:* This property will return a reference to the *same* [AudioClip](AudioClip.md) object on every call. Accessing this property causes no additional memory allocation.
