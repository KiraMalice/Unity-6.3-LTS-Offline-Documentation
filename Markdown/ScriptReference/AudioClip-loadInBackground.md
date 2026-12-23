---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioClip-loadInBackground.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioClip-loadInBackground.html"
source_sha256: bb4a0ad1e7900323f076b2909faab9b14415cedceef6a35dcf26d10d5f5bf370
---

# [AudioClip](AudioClip.md).loadInBackground

[Switch to Manual](../Manual/class-AudioClip.md "Go to AudioClip Component in the Manual")

## Declaration

```csharp
public bool loadInBackground;
```

### Description

Enable this property to load the AudioClip asynchronously in the background instead of on the main thread. Set this property in the Inspector (Read Only).

This property is useful if you have a lot of files or large files to load. If you load them in a separate thread from the main thread, it can help prevent frame rate drops. You can’t change this property during runtime so if you need to set this property, do one of the following before you enter Play mode:

- Enable **Load In Background** in the AudioClip’s Inspector.
- Use [AudioImporter.loadInBackground](AudioImporter-loadInBackground.md).

```csharp
// This script outputs the load status and the loadInBackground setting for each clip. 
// Attach this script to a GameObject in your Scene. 
// Fill the Audio Clips To Preload array with audio clips. 
// In each audio clip, enable Preload Asset Data in the Inspector. 

using UnityEngine;
using System.Collections;

public class LoadInBackgroundExample : MonoBehaviour
{
    public AudioClip[] audioClipsToLoad;

    void Start()
    {
        // Preload audio clips. 
        StartCoroutine(LoadAudioClips());
    }

    private IEnumerator LoadAudioClips()
    {
        foreach (AudioClip clip in audioClipsToLoad)
        {
            // Check if the clip is set to load in the background. 
            if (clip.loadInBackground)
            {
                Debug.Log($"Loading {clip.name} in background.");
            }
            else
            {
                Debug.LogWarning($"AudioClip {clip.name} is NOT set to load in the background.");
            }

            // Check if the audio clip has finished loading. 
            while (clip.loadState == AudioDataLoadState.Loading)
            {
                Debug.Log($"AudioClip {clip.name} is still loading.");
                yield return null; 
            }
            Debug.Log($"AudioClip {clip.name} is fully loaded.");
        }
        Debug.Log("Loading complete.");
    }
}
```
