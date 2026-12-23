---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioClip.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioClip.Create.html"
source_sha256: 9a4265e710ccc25ff05fae1378c1595574df7cf696482dc4b07ff64095355d28
---

# [AudioClip](AudioClip.md).Create

[Switch to Manual](../Manual/class-AudioClip.md "Go to AudioClip Component in the Manual")

## Declaration

```csharp
public static AudioClip Create(string name,
int lengthSamples,
int channels,
int frequency,
bool stream);
```

## Declaration

```csharp
public static AudioClip Create(string name,
int lengthSamples,
int channels,
int frequency,
bool stream,
AudioClip.PCMReaderCallback pcmreadercallback);
```

## Declaration

```csharp
public static AudioClip Create(string name,
int lengthSamples,
int channels,
int frequency,
bool stream,
AudioClip.PCMReaderCallback pcmreadercallback,
AudioClip.PCMSetPositionCallback pcmsetpositioncallback);
```

## Declaration

```csharp
Obsolete 


public static AudioClip Create(string name,
int lengthSamples,
int channels,
int frequency,
bool _3D,
bool stream);
```

## Declaration

```csharp
Obsolete 


public static AudioClip Create(string name,
int lengthSamples,
int channels,
int frequency,
bool _3D,
bool stream,
AudioClip.PCMReaderCallback pcmreadercallback);
```

## Declaration

```csharp
Obsolete 


public static AudioClip Create(string name,
int lengthSamples,
int channels,
int frequency,
bool _3D,
bool stream,
AudioClip.PCMReaderCallback pcmreadercallback,
AudioClip.PCMSetPositionCallback pcmsetpositioncallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of clip. |
| lengthSamples | Number of sample frames. |
| channels | Number of channels per frame. |
| frequency | Sample frequency of clip. |
| \_3D | Audio clip is played back in 3D. |
| stream | True if clip is streamed, that is if the pcmreadercallback generates data on the fly. |
| pcmreadercallback | This callback is invoked to generate a block of sample data. Non-streamed clips call this only once at creation time while streamed clips call this continuously. |
| pcmsetpositioncallback | This callback is invoked whenever the clip loops or changes playback position. |

### Returns

**AudioClip**
A reference to the created AudioClip.

### Description

Creates a user AudioClip with a name and with the given length in samples, channels and frequency.

Set your own audio data with [AudioClip.SetData](AudioClip.SetData.md). Use the [PCMReaderCallback](AudioClip.PCMReaderCallback.md) and [PCMSetPositionCallback](AudioClip.PCMSetPositionCallback.md) delegates to get a callback whenever the clip reads data and changes the position. If `stream` is true, Unity reads in small chunks of data on demand. If it's false, Unity reads all the samples during the creation of the clip.  
  
**Note**: Unity expects you to pass an array with valid audio data (floating-point samples between -1.0 and 1.0) to `PCMReaderCallback`. If no audio data is available, you must fill the array with zeros. Otherwise it will result in unexpected noise or other unwanted sounds during playback.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public int position = 0;
    public int samplerate = 44100;
    public float frequency = 440;

    void Start()
    {
        AudioClip myClip = AudioClip.Create("MySinusoid", samplerate * 2, 1, samplerate, true, OnAudioRead, OnAudioSetPosition);
        AudioSource aud = GetComponent<AudioSource>();
        aud.clip = myClip;
        aud.Play();
    }

    void OnAudioRead(float[] data)
    {
        int count = 0;
        while (count < data.Length)
        {
            data[count] = Mathf.Sin(2 * Mathf.PI * frequency * position / samplerate);
            position++;
            count++;
        }
    }

    void OnAudioSetPosition(int newPosition)
    {
        position = newPosition;
    }
}
```
