---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-spatialBlend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-spatialBlend.html"
source_sha256: aba3e5b9cade2c23f77331f7df027571ad1fc1d33f66ac04d340b6a153a39af5
---

# [AudioSource](AudioSource.md).spatialBlend

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public float spatialBlend;
```

### Description

Sets how much this AudioSource is affected by 3D spatialisation calculations (attenuation, doppler etc). 0.0 makes the sound full 2D, 1.0 makes it full 3D.

Aside from determining if this AudioSource is heard as a 2D or 3D source, this property is useful to morph between the two modes.  
  
3D spatial calculations are applied after stereo panning is determined and can be used in conjunction with panStereo.  
  
Morphing between the 2 modes is useful for sounds that should be progressively heard as normal 2D sounds the closer they are to the listener.
