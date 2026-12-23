---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSpeakerMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSpeakerMode.html"
source_sha256: d2c4ed11cec5b38b1b7110020f0090f368a94a158f1caf137f3a2f5e37d2d83f
---

# AudioSpeakerMode

enumeration

## Declaration

```csharp

```

### Description

The speaker configurations that Unity supports.

Unity supports multiple speaker types. Each speaker type has a different number of channels and is suitable for different device types and situations. The operating system (OS) and hardware determine the final output. Unity requests a mode, but the system might override it. Always check the actual mode at runtime.  
  
**Note:** `AudioSpeakerMode` configures the global audio output layout for the entire application. It doesn't assign an [AudioSource](AudioSource.md) to an individual speaker channel (for example, front left or rear right). To place sounds in the mix, use [AudioSource.panStereo](AudioSource-panStereo.md) for left-right balance on mono or stereo clips, [AudioSource.spatialBlend](AudioSource-spatialBlend.md) and the source position for 3D spatialization, [AudioSource.spread](AudioSource-spread.md) for multichannel clips in speaker space.  
  
The following are common uses for the speaker modes:

- Stereo is the standard default for most applications.
- Use Mono for accessibility reasons.
- Use 5.1 or 7.1 for high-end PC and console setups, home televisions, theaters.
- Use Quad and 5.0 for specific installations.
- Only use Pro Logic if you must support matrix decoding.

Use [AudioSettings.GetConfiguration](AudioSettings.GetConfiguration.md) and [AudioSettings.Reset](AudioSettings.Reset.md) to request a speaker mode at runtime. The device might not accept or support your requested speaker mode. In that case:

- On some platforms, Unity automatically reduces the audio channel count (downmixes) to one your device supports.
- On other platforms, Unity runs the device's native channel count.

To set your project's default speaker mode, go to the [Audio Manager](../Manual/class-AudioManager.md): go to **Edit** > **Project Settings** > **Audio** and set **Default Speaker Mode** to your preferred speaker mode.  
  
The following example demonstrates how to check the current speaker mode at runtime.

```csharp
using UnityEngine;

public class SpeakerModeExample : MonoBehaviour
{
    void Start()
    {
        Debug.Log("Current Speaker Mode: " + AudioSettings.GetConfiguration().speakerMode);
    }
}
```

Additional resources: [AudioSettings](AudioSettings.md), [AudioSource.panStereo](AudioSource-panStereo.md), [AudioSource.spatialBlend](AudioSource-spatialBlend.md), [AudioSource.spread](AudioSource-spread.md), [AudioMixer](Audio.AudioMixer.md), [Audio Manager](../Manual/class-AudioManager.md).

### Properties

| Property | Description |
| --- | --- |
| [Mono](AudioSpeakerMode.Mono.md) | The speakers are mono and contain one channel. |
| [Stereo](AudioSpeakerMode.Stereo.md) | The speakers are stereo and contain two channels. |
| [Quad](AudioSpeakerMode.Quad.md) | The Quad 4.0 speaker setup which contains four channels. |
| [Surround](AudioSpeakerMode.Surround.md) | The Surround 5.0 speaker setup which contains five channels. |
| [Mode5point1](AudioSpeakerMode.Mode5point1.md) | The Surround 5.1 speaker setup which contains six channels. |
| [Mode7point1](AudioSpeakerMode.Mode7point1.md) | The Surround 7.1 speaker setup which contains eight channels. |
| [Prologic](AudioSpeakerMode.Prologic.md) | Stereo output, but data is encoded in a way that is picked up by a Pro Logic or Pro Logic 2 decoder and split into a 5.1 speaker setup. |
