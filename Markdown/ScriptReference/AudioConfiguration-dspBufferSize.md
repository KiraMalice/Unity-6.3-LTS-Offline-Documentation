---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioConfiguration-dspBufferSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioConfiguration-dspBufferSize.html"
source_sha256: 52c32832643f1a6f05d8a5c23560f7a5d93dfc37f452d1bcb948ad19868110c5
---

# [AudioConfiguration](AudioConfiguration.md).dspBufferSize

## Declaration

```csharp
public int dspBufferSize;
```

### Description

The length of the DSP buffer in samples determining the latency of sounds by the audio output device.

This buffer size only accounts for the size of a single DSP buffer. It doesn't include additional latency caused by multiple DSP buffers or buffers from your platform's audio system.  
  
You can use AudioSettings.GetConfiguration.dspBufferSize or [AudioSettings.GetDSPBufferSize](AudioSettings.GetDSPBufferSize.md) to get the DSP buffer size but it's recommended you use AudioSettings.GetConfiguration.dspBufferSize.
For a code example that shows each of the DSP buffer sizes, refer to [AudioSettings.Reset](AudioSettings.Reset.md).

```csharp
// This script changes the settings of the audio configuration programatically. 
// Attach this script to a GameObject in your Scene. Also assign an AudioSource component in the Inspector and 
// assign an audio clip to the AudioSource. 

using UnityEngine;

public class AudioConfigurationExample : MonoBehaviour
{
    void Start()
    {
        AudioSource source = GetComponent<AudioSource>();

        AudioConfiguration config = AudioSettings.GetConfiguration();

        // Change each configuration to your preferred setting. 
        config.speakerMode = AudioSpeakerMode.Stereo;
        config.dspBufferSize = 64;

        AudioSettings.Reset(config);
        // Play the audio. 
        source.Play();
    }
}
```
