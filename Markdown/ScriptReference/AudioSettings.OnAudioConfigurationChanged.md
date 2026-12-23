---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSettings.OnAudioConfigurationChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSettings.OnAudioConfigurationChanged.html"
source_sha256: 170a4355ff6d726a3ee2c42ffb5eddc6e7a7608b4541d1a641c86782e54cd7f6
---

# [AudioSettings](AudioSettings.md).OnAudioConfigurationChanged

[Switch to Manual](../Manual/class-AudioSettings.md "Go to AudioSettings Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | This parameter is true if the user changes the audio output device during runtime. |

### Description

Unity calls this event whenever the global audio settings change.

The settings change when you use [AudioSettings.Reset](AudioSettings.Reset.md), but an external factor can also change them. For example:

- The OS control panel changes the sample rate.
- The user changes the default output device, for example if they plug in an HDMI monitor or a USB headset.

For a code example with a large range of setting options, refer to [AudioSettings.Reset](AudioSettings.Reset.md).

```csharp
// This script creates a row of buttons, one for each AudioSpeakerMode. 
// When you press one of the buttons, Unity will play the audio with the new speaker mode. 
// Attach this script and an AudioSource component (with an audio clip) to a GameObject in your Scene.
// If any of the options are not available on your system, it will throw an error. 

using UnityEngine;
using System;

public class AudioConfigurationChangedExample : MonoBehaviour
{
    void OnEnable()
    {
        AudioSettings.OnAudioConfigurationChanged += OnAudioConfigurationChanged;
    }

    void OnDisable()
    {
        AudioSettings.OnAudioConfigurationChanged -= OnAudioConfigurationChanged;
    }

    void OnAudioConfigurationChanged(bool deviceWasChanged)
    {
        Debug.Log(deviceWasChanged ? "Device was changed" : "Reset was called");
        if (deviceWasChanged)
        {
            AudioConfiguration config = AudioSettings.GetConfiguration();
            config.dspBufferSize = 512;
            if (!AudioSettings.Reset(config))
            {
                Debug.LogError("Failed to reset AudioConfiguration after device change.");
            }
        }
        GetComponent<AudioSource>().Play();
    }

    AudioSpeakerMode GUIRow(AudioSpeakerMode value, ref bool modified)
    {
        // Add all the values in the enum to an array. 
        Array audioSpeakerModes = Enum.GetValues(typeof(AudioSpeakerMode));

        GUILayout.BeginHorizontal();
        GUILayout.Button("Speaker mode = " + value.ToString());

        // Loop through the AudioSpeakerMode enum. 
        foreach (AudioSpeakerMode speakerMode in audioSpeakerModes)
        {
            // Set the button name to the name of the enum value. 
            string s = speakerMode.ToString();

            // Add brackets to the button name to show the current selected button. 
            if (speakerMode == value)
                s = "[" + s + "]";

            // Create a button for each valid speaker mode. 
            if (GUILayout.Button(s))
            {
                value = speakerMode;
                modified = true;
            }
        }

        GUILayout.EndHorizontal();
        return value;
    }

    void OnGUI()
    {
        bool modified = false;

        AudioConfiguration config = AudioSettings.GetConfiguration();

        config.speakerMode = GUIRow(config.speakerMode, ref modified);

        if (modified)
            AudioSettings.Reset(config);
    }
}
```
