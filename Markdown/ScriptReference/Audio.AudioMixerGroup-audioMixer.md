---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioMixerGroup-audioMixer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioMixerGroup-audioMixer.html"
source_sha256: e01edd135dfc37ccc2043afd374c9c23c243c9d70f77f8ccd4bba9f9ebbb1e82
---

# [AudioMixerGroup](Audio.AudioMixerGroup.md).audioMixer

## Declaration

```csharp
public Audio.AudioMixer audioMixer;
```

### Description

Gain access to the [AudioMixer](Audio.AudioMixer.md) that this AudioMixerGroup belongs to (Read Only).

This property is useful if you want to access the [AudioMixer](Audio.AudioMixer.md) and modify its properties or the properties of its groups dynamically.

```csharp
using UnityEngine;
using UnityEngine.Audio;

public class ExampleAudioMixer : MonoBehaviour
{
    public AudioMixerGroup audioMixerGroup;

    void Start()
    {
        // Output the name of the AudioMixer that this AudioMixerGroup belongs to
        AudioMixer parentMixer = audioMixerGroup.audioMixer;
        Debug.Log("AudioMixer Name: " + parentMixer.name);

        // Use the exposed parameters of different AudioMixerGroups to change the volume of those groups. 
        // Make sure to expose the parameters you want to change in your groups and rename them to something memorable. 
        // "TestVolume" and "MainVolume" are the exposed and renamed volume parameters of 2 different AudioMixerGroups. 
        parentMixer.SetFloat("TestVolume", -80f);
        parentMixer.SetFloat("MainVolume", 5.0f);
    }
}
```
