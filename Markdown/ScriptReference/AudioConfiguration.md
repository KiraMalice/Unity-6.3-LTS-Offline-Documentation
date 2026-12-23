---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioConfiguration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioConfiguration.html"
source_sha256: 205fedfc010b423509130f2f42d6969d9890fdd59f9317e5ab684f70830d6158
---

# AudioConfiguration

struct in
UnityEngine

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp

```

### Description

Specifies the current properties or desired properties to be set for the audio system.

Use these properties to change how Unity outputs all audio in your project, including how many sounds can play at one time and what speaker mode to use.   
  
For a longer example, refer to [AudioSettings.Reset](AudioSettings.Reset.md).  
  
Additional resources: [AudioSpeakerMode](AudioSpeakerMode.md), [AudioSettings.GetConfiguration](AudioSettings.GetConfiguration.md).

```csharp
// This script changes all the settings of the audio configuration programatically. 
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
        config.sampleRate = 48000;
        config.numRealVoices = 16;
        config.numVirtualVoices = 128;

        AudioSettings.Reset(config);
        // Play the audio. 
        source.Play();
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [dspBufferSize](AudioConfiguration-dspBufferSize.md) | The length of the DSP buffer in samples determining the latency of sounds by the audio output device. |
| [numRealVoices](AudioConfiguration-numRealVoices.md) | The current maximum number of simultaneously audible sounds in the game. |
| [numVirtualVoices](AudioConfiguration-numVirtualVoices.md) | The maximum number of managed sounds in the game. Beyond this limit sounds will simply stop playing. |
| [sampleRate](AudioConfiguration-sampleRate.md) | The current sample rate of the audio output device used. |
| [speakerMode](AudioConfiguration-speakerMode.md) | The current speaker mode used by the audio output device. |
