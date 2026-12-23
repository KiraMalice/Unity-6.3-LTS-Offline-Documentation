---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioListener-pause.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioListener-pause.html"
source_sha256: 264ecbcd47a3eb70add3109abdbb959f251d3e6d63c06d853a42d5e215221b48
---

# [AudioListener](AudioListener.md).pause

[Switch to Manual](../Manual/class-AudioListener.md "Go to AudioListener Component in the Manual")

## Declaration

```csharp
public static bool pause;
```

### Description

The paused state of the audio system.

If set to true, all AudioSources playing will be paused. This works in the same way as pausing the game in the editor. While the pause-state is true, the [AudioSettings.dspTime](AudioSettings-dspTime.md) will be frozen and further AudioSource play requests will start off paused. If you want certain sounds to still play during the pause, you need to set the ignoreListenerPause property on the AudioSource to true for these. This is typically menu item sounds or background music for the menu. Any scheduled play requests will be frozen in time, so that if you scheduled a sound to play after 3 seconds and paused the audio system 1 second after this, the scheduled sounds will start playing 2 seconds after unpausing.
