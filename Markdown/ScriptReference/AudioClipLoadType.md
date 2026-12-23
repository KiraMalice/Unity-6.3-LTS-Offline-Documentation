---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioClipLoadType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioClipLoadType.html"
source_sha256: 3f6b4222ca3e99cdff0025b34963ff5ab52111443b5272a39b6626169c9c2170
---

# AudioClipLoadType

enumeration

## Declaration

```csharp

```

### Description

Determines how the audio clip is loaded in.

Determines whether the audio clip will be either loaded in memory in compressed form, such that every playback will decode the data on the fly ("CompressedInMemory"), decompressed at Scene startup such that the clip can be played back at very low CPU usage and the audio data in it can be modified ("DecompressOnLoad"), or streamed directly from the disk which will typically result in the lowest memory usage, as only the data for a short stream buffer needs to be kept in memory ("Streaming").

### Properties

| Property | Description |
| --- | --- |
| [DecompressOnLoad](AudioClipLoadType.DecompressOnLoad.md) | The audio data is decompressed when the audio clip is loaded. |
| [CompressedInMemory](AudioClipLoadType.CompressedInMemory.md) | The audio data of the clip will be kept in memory in compressed form. |
| [Streaming](AudioClipLoadType.Streaming.md) | Streams audio data from disk. |
