---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoClip-audioTrackCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoClip-audioTrackCount.html"
source_sha256: 572041728d78aa01e53e44423b760213db8da75511444e56b2240c5a42ca7c49
---

# [VideoClip](Video.VideoClip.md).audioTrackCount

## Declaration

```csharp
public ushort audioTrackCount;
```

### Description

Gets the number of audio tracks that are embedded in the video clip. (Read Only).

A video clip can contain multiple audio tracks. It can have separate audio tracks for different languages, commentary, accessibility, or to separate music, sound effects and voices. This is useful because you can:

- Monitor the different audio tracks.
- Play certain tracks depending on the context or user’s choice.
- Change the volume on certain tracks.
- Mute certain tracks.

To enable or deactivate a certain audio track from the clip, use [VideoPlayer.EnableAudioTrack](Video.VideoPlayer.EnableAudioTrack.md).  
  
Additional resources: [VideoClip.GetAudioLanguage](Video.VideoClip.GetAudioLanguage.md), [VideoPlayer.EnableAudioTrack](Video.VideoPlayer.EnableAudioTrack.md), [VideoPlayer.SetDirectAudioMute](Video.VideoPlayer.SetDirectAudioMute.md), [VideoPlayer.SetDirectAudioVolume](Video.VideoPlayer.SetDirectAudioVolume.md).

```csharp
using UnityEngine;
using UnityEngine.Video;

public class AudioTrackCountExample : MonoBehaviour
{
    VideoPlayer videoPlayer;

    int currentTrack;

    void Start()
    {
        videoPlayer = GetComponent<VideoPlayer>();
        VideoClip videoClip = videoPlayer.clip;

        // Loop through all tracks and deactivate all except the first.
        for (ushort i = 1; i < videoClip.audioTrackCount; i++)
        {
            videoPlayer.EnableAudioTrack(i, false);
        }
        videoPlayer.Play();
    }

    void Update()
    {
        // Press the Spacebar to change audio track. 
        if (Input.GetKeyDown(KeyCode.Space))
        {
            ChangeAudioTrack();
        }
    }

    public void ChangeAudioTrack()
    {
        // VideoPlayer needs to stop before it can change track. 
        videoPlayer.Stop();

        videoPlayer.EnableAudioTrack((ushort)currentTrack, false);
        currentTrack = (currentTrack + 1) % videoPlayer.audioTrackCount;
        videoPlayer.EnableAudioTrack((ushort)currentTrack, true);

        videoPlayer.Play();
    }
}
```
