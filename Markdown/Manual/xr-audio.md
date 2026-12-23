---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/xr-audio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/xr-audio.html"
source_sha256: 4fa79165306b7908951b35a623c13ddf0a8704414c79e1ebd92970ede04f68a7
---

# XR audio

You can use 3D audio to enhance the immersiveness of your XR game or application. 3D audio goes beyond typical stereo or multi-speaker audio setups that change only the relative volume of point audio sources in each speaker.

An [ambisonic decoder plug-in](AudioDevelopAmbisonicDecoder.md) decodes specially recorded ambisonic audio. You often use ambisonic encoding for ambient sound sources, sometimes called an audio skybox.

You can use both spatializer and ambisonic decoder plug-ins outside of VR applications, although they might not have the same fidelity without head tracking.

For more information about audio spatializer solutions for XR projects, refer to [Audio spatializers in XR](VRAudioSpatializer.md).

## Additional resources

- [Introduction to ambisonic audio](AmbisonicAudio.md)
- [Use ambisonic audio in your project](audio-ambisonic-instructions)
- [Introduction to ambisonic audio decoders](audio-ambisonic-decoder)
- [Audio Spatializer SDK](AudioSpatializerSDK.md)
