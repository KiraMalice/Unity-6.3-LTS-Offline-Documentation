---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VideoEncodingProfile.H264Baseline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VideoEncodingProfile.H264Baseline.html"
source_sha256: eeaac9de2a2231e4f2f5370952fed362ac0a453de6e0e22a7f0a07c3de4ec699
---

# [VideoEncodingProfile](VideoEncodingProfile.md).H264Baseline

## Declaration

```csharp

```

### Description

Encode video with the H.264 Baseline profile, the simplest profile with the broadest device compatibility.

This is the most basic level of the encoder profiles. The decoding process for this profile is less complex, which is suitable for devices with lightweight processing. This profile doesn’t include advanced features, such as B-frames or Context-Adaptive Binary Arithmetic Coding (CABAC) which sometimes can cause bugs. Therefore, the baseline profile code is usually safer and less prone to bugs. The simpler the profile, the less the compression. As the baseline profile is the simplest of all three profiles, compression with this profile yields slightly bigger files.
Use this profile for simpler devices with limited processing power, like mobile phones or embedded systems.
