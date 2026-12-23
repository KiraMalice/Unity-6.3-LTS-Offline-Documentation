---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.PlayScheduled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.PlayScheduled.html"
source_sha256: 18e2aa218c16d7ee010e8739b98b2c5b4e705f4084959b0a63f95dd2c3318e96
---

# [AudioSource](AudioSource.md).PlayScheduled

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public void PlayScheduled(double time);
```

### Parameters

| Parameter | Description |
| --- | --- |
| time | Absolute start time in seconds on the [AudioSettings.dspTime](AudioSettings-dspTime.md) timeline. Schedule a time slightly in the future (~100-200ms) so the audio system can prepare playback. |

### Description

Plays the [clip](AudioSource-clip.md) at a specific time on the absolute time-line that AudioSettings.dspTime reads from.

This is the preferred way to stitch AudioClips in music players because it is independent of the frame rate and gives the audio system enough time to prepare the playback of the sound to fetch it from media where the opening and buffering takes a lot of time (streams) without causing sudden CPU spikes.  
  
If `time` is less than the current [AudioSettings.dspTime](AudioSettings-dspTime.md), playback starts as soon as possible (typically immediately), not at that past instant. Any audio that would have played while `time` was in the past is not reproduced.  
  
If `time` is negative, it is treated as `0` (start without an absolute schedule delay).  
  
If the [AudioSource.resource](AudioSource-resource.md) is an AudioRandomContainer, a schedule time in the past can seek into the clip to preserve timing. If the lateness exceeds the clip length, that playback might not occur.

```csharp
using UnityEngine;
using System.Collections;

// Basic demonstration of a music system that uses PlayScheduled to preload and sample-accurately
// stitch two AudioClips in an alternating fashion.  The code assumes that the music pieces are
// each 16 bars (4 beats / bar) at a tempo of 140 beats per minute.
// To make it stitch arbitrary clips just replace the line
//   nextEventTime += (60.0 / bpm) * numBeatsPerSegment
// by
//   nextEventTime += clips[flip].length;

[RequireComponent(typeof(AudioSource))]
public class ExampleClass : MonoBehaviour
{
    public float bpm = 140.0f;
    public int numBeatsPerSegment = 16;
    public AudioClip[] clips = new AudioClip[2];

    private double nextEventTime;
    private int flip = 0;
    private AudioSource[] audioSources = new AudioSource[2];
    private bool running = false;

    void Start()
    {
        for (int i = 0; i < 2; i++)
        {
            GameObject child = new GameObject("Player");
            child.transform.parent = gameObject.transform;
            audioSources[i] = child.AddComponent<AudioSource>();
        }

        nextEventTime = AudioSettings.dspTime + 2.0f;
        running = true;
    }

    void Update()
    {
        if (!running)
        {
            return;
        }

        double time = AudioSettings.dspTime;

        if (time + 1.0f > nextEventTime)
        {
            // We are now approx. 1 second before the time at which the sound should play,
            // so we will schedule it now in order for the system to have enough time
            // to prepare the playback at the specified time. This may involve opening
            // buffering a streamed file and should therefore take any worst-case delay into account.
            audioSources[flip].clip = clips[flip];
            audioSources[flip].PlayScheduled(nextEventTime);

            Debug.Log("Scheduled source " + flip + " to start at time " + nextEventTime);

            // Place the next event 16 beats from here at a rate of 140 beats per minute
            nextEventTime += 60.0f / bpm * numBeatsPerSegment;

            // Flip between two audio sources so that the loading process of one does not interfere with the one that's playing out
            flip = 1 - flip;
        }
    }
}
```

The example at [AudioSource.SetScheduledEndTime](AudioSource.SetScheduledEndTime.md) shows how you can play two audio clips without pops or clicks between the clips. The approach is to have two AudioSources with clips attached, and queue up each clip using its AudioSource.  
  
Additional resources: [AudioSource.SetScheduledStartTime](AudioSource.SetScheduledStartTime.md).
