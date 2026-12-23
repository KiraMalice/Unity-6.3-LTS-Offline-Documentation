---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-panStereo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-panStereo.html"
source_sha256: 922c93855808c97dece9de2378bb46839dc330d7181faf61c74020525797c345
---

# [AudioSource](AudioSource.md).panStereo

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public float panStereo;
```

### Description

Pans a playing sound in a stereo way (left or right). This only applies to sounds that are Mono or Stereo.

This pan is applied before 3D panning calculations are considered. In other words, stereo panning affects the left right balance of the sound before it is spatialised in 3D.  
  
Mono sounds are panned from left to right using constant power panning (non linear fade). This means when pan = 0.0, the balance for the sound in each speaker is 71% left and 71% right, not 50% left and 50% right. This gives (audibly) smoother pans.  
  
Stereo sounds heave each left/right value faded up and down according to the specified pan position. This means when pan = 0.0, the balance for the sound in each speaker is 100% left and 100% right. When pan = -1.0, only the left channel of the stereo sound is audible, when pan = 1.0, only the right channel of the stereo sound is audible.  
  
Values range from -1.0 to 1.0.  
  
-1.0 = Full left
0.0 = center
1.0 = full right  
  
Default = 0.0.

```csharp
no example available in C#
```
