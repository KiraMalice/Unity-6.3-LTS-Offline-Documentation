---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ChannelBuffer-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ChannelBuffer-ctor.html"
source_sha256: 80aaf76322b12ceada2cc4de2a3649afc91b9e36c2ce689c1a3e2a9e1337937d
---

**Removed**

# ChannelBuffer Constructor

## Declaration

```csharp
Obsolete 


public ChannelBuffer(Span<float> buffer,
int channels);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buffer | A span of floats that will work as the backing buffer. |
| channels | The number of audio channels in the buffer |

### Description

Creates a new ChannelBuffer instance using the as a backing memory store.

Setting content using [[this[int, int ]]] will be reflected if another ChannelBuffer is created
and the same indices are being read back. No other guarantees are given with respect to layout / packing.
